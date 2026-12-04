#!/usr/bin/env python3
"""Compose analysis/REPORT.md from the extracted artifacts."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "out"))
REPORT = os.path.normpath(os.path.join(HERE, "..", "REPORT.md"))

META = "/vercel/sandbox/uploads/c11a2db1-7b6e-4a23-b8de-0801bbfb27c2/original/global-metadata.dat"
SO = "/vercel/sandbox/uploads/94ba928b-5375-46a0-81f7-cf45f7aeaa89/original/libil2cpp.so"


def read(name):
    return open(os.path.join(OUT, name)).read()


def table(tsv, limit=None):
    rows = [r.split("\t") for r in tsv.strip("\n").split("\n")]
    head, body = rows[0], rows[1:]
    if limit:
        body = body[:limit]
    wid = [max(len(r[i]) for r in rows) for i in range(len(head))]
    out = ["| " + " | ".join(h.ljust(wid[i]) for i, h in enumerate(head)) + " |",
           "|" + "|".join("-" * (w + 2) for w in wid) + "|"]
    for r in body:
        out.append("| " + " | ".join(c.ljust(wid[i]) for i, c in enumerate(r)) + " |")
    return "\n".join(out)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    s = json.load(open(os.path.join(OUT, "summary.json")))
    e = json.load(open(os.path.join(OUT, "elf_summary.json")))
    nss = read("namespaces.tsv").strip("\n").split("\n")[1:]
    nss = [(r.split("\t")[0], int(r.split("\t")[1])) for r in nss]
    asm_tbl = table(read("assemblies.tsv"))
    hdr_tbl = table(read("header.tsv"))
    urls = [u for u in read("urls.txt").strip().split("\n") if u]
    doms = [d for d in read("domains.txt").strip().split("\n") if d]
    hooks = e["hooks"]

    L = []
    w = L.append
    w("# libil2cpp.so + global-metadata.dat — full inspection\n")
    w("Read-only analysis. The two inputs were never executed, modified or uploaded.\n")
    w("## 1. Identification\n")
    w("| | libil2cpp.so | global-metadata.dat |")
    w("|---|---|---|")
    w(f"| size | {os.path.getsize(SO):,} B | {os.path.getsize(META):,} B |")
    w(f"| sha256 | `{sha(SO)}` | `{sha(META)}` |")
    w("| format | ELF64 little-endian, `ET_DYN`, AArch64 (e_machine 0xB7), stripped | Unity IL2CPP metadata, "
      f"magic `0x{s['sanity'][2:]}`, layout v{s['version']} |")
    w("| role | Unity IL2CPP runtime, arm64-v8a, hardened | managed metadata (names, types, literals) |")
    w("")
    w("Product: **Garena Free Fire** (`com.dts.freefireth`, domains `freefiremobile.com`, `garena.sg`, "
      "`garenanow.com`), development channel: build path `D:/BuildOutput_PRELive_astc/FFVersion/br_latest/...`, "
      "internal namespaces `COW`, `COW.GamePlay`, `COW.Gameplay.UGC`.\n")
    w("## 2. Metadata layout (v31, 0x100-byte header)\n")
    w(hdr_tbl)
    w("")
    w("Every section is contiguous, each size is an exact multiple of its record size, and the last "
      f"section ends at byte {s['file_size']:,} — exactly EOF. Nothing is truncated or encrypted.\n")
    w("| metric | value |")
    w("|---|---|")
    w(f"| assemblies / images | {s['assemblies']} |")
    w(f"| type definitions | {s['types']:,} |")
    w(f"| methods | {s['methods']:,} |")
    w(f"| fields | {s['fields']:,} |")
    w(f"| properties / events | {s['properties']:,} / {s['events']} |")
    w(f"| string literals | {s['string_literals']:,} |")
    w(f"| strings in heap | {s['string_heap_strings']:,} |")
    w(f"| distinct namespaces | {s['namespaces']} |")
    w("")
    w("## 3. Assemblies\n")
    w(asm_tbl)
    w("")
    w("## 4. Namespaces (all 298)\n")
    w(table(read("namespaces.tsv")))
    w("")
    w("## 5. String literals\n")
    w(f"{s['string_literals']:,} literals, all plaintext, {s['urls']} URLs on {s['domains']} domains.\n")
    w("Domains:\n")
    w("\n".join(f"- `{d}`" for d in doms))
    w("\nNotable URLs:\n")
    w("\n".join(f"- `{u}`" for u in urls if "freefire" in u or "garena" in u or "appsflyer" in u))
    w("")
    w("## 6. ELF layout\n")
    w(read("elf_report.md").split("## Segments")[1].split("## Dynamic")[0].join(["## Segments", ""]))
    w("## 7. Dynamic section\n")
    w(f"- NEEDED: {', '.join(e['needed'])}")
    w(f"- DT_INIT: `{e['dt_init']}` — inside the grafted stub (`init_in_stub={e['init_in_stub']}`)")
    w(f"- DT_FLAGS_1: 1 (now / no lazy binding)")
    w("")
    w("## 8. Symbol table condition\n")
    ds = e["dynsym"]
    w(f"- {ds['total']:,} entries, {ds['undef']} undefined imports, {ds['defined']:,} defined")
    w(f"- `sh_info` = {ds['sh_info']} (locals after index 1 is invalid), "
      f"{ds['bad_shndx']} entries reference section 24, which does not exist (only 0–23)")
    w("- defined entries have `st_name = 0` (nameless) and encoded values: a constant dword `0x0a000000`, "
      "then a section-relative address carrying a `0x80000000` flag, then the size")
    w("- `.hash` (nchain 2704) and `.gnu.hash` (symoffset 298) were regenerated to match that table")
    w("- conclusion: the dynamic symbol table was produced by the packer, not by the linker; the original "
      "exported names survive only as unreferenced strings in `.dynstr`")
    w("")
    w("## 9. The grafted stub\n")
    for a in e["appended"]:
        w(f"- PT_LOAD file `{a['off']}` → vaddr `{a['va']}`, filesz `{a['filesz']}`, memsz `{a['memsz']}`")
    w("")
    w("Strings in the grafted region (all):\n")
    w("\n".join(f"- `{x}`" for x in e["stub_strings"]))
    w("")
    w(f"## 10. Hook surface ({len(hooks)} names)\n")
    w("\n".join(f"- `{h}`" for h in hooks))
    w("")
    w("## 11. Anomalies\n")
    w("- 4 PT_LOAD entries share file offset `0xaf70000` but map to different vaddrs "
      "(`0xb1c8000`, `0xb1cc000`, `0xb1d0000`) — impossible for a linker, normal for an appended stub")
    w("- `DT_INIT` (`0xb1ca42c`) executes stub code before any Unity code")
    w("- `.dynsym` lives in the grafted segment (`0xb1d8470`), not next to `.dynstr`")
    w("- 40 dynamic symbols point past the section table; 2,366 defined symbols are nameless")
    w("- `.text` is intact: entropy 6.69, valid AArch64 at the entry point `0x32269d4`, so code was not "
      "encrypted in place; the `stub_decrypt_elf` path covers an embedded payload, not `.text`")
    w("")
    w("## 12. What this means\n")
    w("- The metadata is undefended: names, namespaces, signatures and literals are directly readable, so "
      "a full managed-code recovery (Il2CppDumper / Cpp2IL with matching dummy DLLs) needs no special work.")
    w("- The `.so` carries an ELF packer/hook layer whose purpose is to intercept runtime entry points "
      "(`il2cpp_init`, `il2cpp_runtime_invoke`, `InitializeAllMethodMetadata`, `LoadMetadataFile`, "
      "`unity_fileaccessor_read`) and, for other engine targets, `JNI_OnLoad`, UE4 `FPakInfo_Serialize`, "
      "cocos2d `JNI_OnLoad`. It also handles Android 15 16 KB page alignment (`libunpacker_16k_align.so`).")
    w("- Not established: that these two files are the same build (would need the code-registration table), "
      "and the exact Unity editor version (v31 is the 2022.x-generation layout; neither file stores a "
      "version string).")
    w("")
    w("## 13. Artifacts\n")
    w("| file | contents |")
    w("|---|---|")
    w("| `out/summary.json` | metadata totals and section map |")
    w("| `out/header.tsv` | 31 metadata sections: offset, size, end |")
    w("| `out/assemblies.tsv` | 56 assemblies with type/method/field counts |")
    w("| `out/namespaces.tsv` | all 298 namespaces with type counts |")
    w("| `out/types.tsv` | all 43,627 types (assembly, namespace, name, counts, token) |")
    w("| `out/methods.tsv.gz` | all 336,329 methods |")
    w("| `out/string_literals.txt` | all 51,009 literals, escaped |")
    w("| `out/urls.txt`, `out/domains.txt` | endpoints found in literals |")
    w("| `out/elf_report.md`, `out/elf_summary.json` | segments, sections, dynamic tags, stub |")
    w("| `tools/*.py` | the read-only parsers used |")

    open(REPORT, "w").write("\n".join(L) + "\n")
    print("wrote", REPORT, len("\n".join(L)), "bytes")


if __name__ == "__main__":
    main()
