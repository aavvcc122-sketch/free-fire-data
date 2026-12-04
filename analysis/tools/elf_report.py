#!/usr/bin/env python3
"""Read-only structural report for the IL2CPP shared object: layout, imports,
dynamic tags and the appended ELF loader/hook stub."""
import json
import os
import struct

SO = "/vercel/sandbox/uploads/94ba928b-5375-46a0-81f7-cf45f7aeaa89/original/libil2cpp.so"
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out"))

PT = {0: "NULL", 1: "LOAD", 2: "DYNAMIC", 3: "INTERP", 4: "NOTE", 6: "PHDR",
      7: "TLS", 0x6474E550: "GNU_EH_FRAME", 0x6474E551: "GNU_STACK",
      0x6474E552: "GNU_RELRO", 0x6474E553: "GNU_PROPERTY"}
SHT = {0: "NULL", 1: "PROGBITS", 2: "SYMTAB", 3: "STRTAB", 4: "RELA", 5: "HASH",
       6: "DYNAMIC", 7: "NOTE", 8: "NOBITS", 9: "REL", 11: "DYNSYM",
       14: "INIT_ARRAY", 15: "FINI_ARRAY", 18: "GROUP", 19: "SHT_RELR",
       0x6FFFFFF6: "GNU_HASH", 0x6FFFFFFD: "VERDEF", 0x6FFFFFFF: "VERSYM",
       0x70000001: "ARM_EXIDX_X", 0x70000003: "ARM_ATTRIBUTES"}
DT = {1: "NEEDED", 12: "INIT", 13: "FINI", 25: "INIT_ARRAY", 26: "FINI_ARRAY",
      27: "INIT_ARRAYSZ", 28: "FINI_ARRAYSZ", 5: "STRTAB", 10: "STRSZ",
      14: "SONAME", 24: "BIND_NOW", 30: "FLAGS_1", 0x6FFFFFFB: "FLAGS_1_ALT"}
DF_1 = {0x1: "NOW", 0x2: "GLOBAL", 0x4: "GROUP", 0x8: "NODELETE",
        0x10: "LOADFLTR", 0x40: "INITFIRST", 0x100: "PIE"}


def main() -> None:
    d = open(SO, "rb").read()
    os.makedirs(OUT, exist_ok=True)
    assert d[:4] == b"\x7fELF" and d[4] == 2 and d[5] == 1
    etype, emach, ver, entry, phoff, shoff, flags, ehsz, phesz, phnum, shesz, shnum, shstrndx = \
        struct.unpack_from("<HHIQQQIHHHHHH", d, 16)

    phdrs = []
    for i in range(phnum):
        p_type, p_flags, p_off, p_va, p_pa, p_fsz, p_msz, p_align = struct.unpack_from(
            "<IIQQQQQQ", d, phoff + i * phesz)
        phdrs.append(dict(type=p_type, flags=p_flags, off=p_off, va=p_va, pa=p_pa,
                          filesz=p_fsz, memsz=p_msz, align=p_align))

    secs = []
    shstr_off = struct.unpack_from("<Q", d, shoff + shstrndx * shesz + 24)[0]
    for i in range(shnum):
        b = d[shoff + i * shesz: shoff + (i + 1) * shesz]
        name_i, s_type, s_flags, s_addr, s_off, s_size, s_link, s_info, s_align, s_entsz = \
            struct.unpack_from("<IIQQQQIIQQ", b, 0)
        e = d.find(b"\0", shstr_off + name_i)
        secs.append(dict(index=i, name=d[shstr_off + name_i:e].decode(), type=s_type,
                         flags=s_flags, addr=s_addr, off=s_off, size=s_size,
                         link=s_link, info=s_info, entsz=s_entsz))

    loads = [p for p in phdrs if p["type"] == 1]
    # The genuine image ends before 0xaf70000 in file terms; later LOADs were
    # grafted on by the packer (three share p_offset 0xaf70000, one is the
    # segment that actually holds .dynsym).
    appended = [p for p in loads if p["off"] >= 0xaf70000]
    orig_end = max(p["va"] + p["memsz"] for p in loads if p not in appended)

    # dynamic
    dyn = {}
    dyn_sec = next((s for s in secs if s["type"] == 6), None)
    if dyn_sec:
        for i in range(dyn_sec["size"] // 16):
            tag, val = struct.unpack_from("<qQ", d, dyn_sec["off"] + i * 16)
            dyn.setdefault(tag, []).append(val)

    def v2o(va):
        for p in phdrs:
            if p["type"] == 1 and p["va"] <= va < p["va"] + p["filesz"]:
                return p["off"] + (va - p["va"])
        for s in secs:
            if s["addr"] <= va < s["addr"] + s["size"]:
                return s["off"] + (va - s["addr"])
        return None

    strtab = dyn[5][0]
    strsz = dyn[10][0]
    stroff = v2o(strtab)
    dstr = d[stroff:stroff + strsz]

    def dstr_at(v):
        e = dstr.find(b"\0", v)
        return dstr[v:e].decode("utf-8", "replace")

    needed = [dstr_at(v) for v in dyn.get(1, [])]

    # dynsym
    ds = next(s for s in secs if s["type"] == 11)
    n_sym = ds["size"] // 24
    und = defined = 0
    bad_ndx = []
    defined_names = []
    shndx_hist = {}
    for i in range(n_sym):
        b = d[ds["off"] + i * 24: ds["off"] + (i + 1) * 24]
        st_name, st_info, st_other, st_shndx, st_value, st_size = struct.unpack("<IBBHQQ", b)
        shndx_hist[st_shndx] = shndx_hist.get(st_shndx, 0) + 1
        if st_shndx == 0:
            und += 1
        else:
            defined += 1
            if st_shndx >= shnum:
                e = dstr.find(b"\0", st_name)
                bad_ndx.append((i, dstr[st_name:e].decode("utf-8", "replace"),
                                st_shndx, st_value, st_size))
            elif len(defined_names) < 20:
                e = dstr.find(b"\0", st_name)
                defined_names.append(dstr[st_name:e].decode("utf-8", "replace"))

    # stub region: grafted segments other than the one holding .dynsym
    dyn_seg = next((p for p in appended if p["off"] <= ds["off"] < p["off"] + p["filesz"]), None)
    stub_parts = [d[p["off"]:p["off"] + p["filesz"]] for p in appended if p is not dyn_seg]
    stub = b"".join(stub_parts)
    grafted_bytes = sum(p["filesz"] for p in appended)
    import re
    stub_strings = sorted({m.group().decode() for m in re.finditer(rb"[ -~]{5,}", stub)})

    hooks = sorted({m.group().decode() for m in re.finditer(rb"ELF_HOOK_[A-Za-z0-9_]+", d)})
    ano = sorted({m.group().decode() for m in re.finditer(rb"AnoSDK[A-Za-z0-9_]*", d)})

    # section -> segment map
    orphan_secs = []
    for s in secs:
        if s["type"] == 8 or s["size"] == 0:
            continue
        hit = any(p["type"] == 1 and p["off"] <= s["off"] < p["off"] + p["filesz"] for p in phdrs)
        if not hit:
            orphan_secs.append(s["name"])

    # entropy samples
    import collections, math
    def ent(off, n=1 << 20):
        b = d[off:off + n]
        c = collections.Counter(b)
        return round(-sum(v / len(b) * math.log2(v / len(b)) for v in c.values()), 2)

    lines = []
    w = lines.append
    w(f"# ELF report: libil2cpp.so\n")
    w(f"size: {len(d)}  type: {'DYN' if etype == 3 else etype}  machine: 0x{emach:x} (AArch64)")
    w(f"entry: 0x{entry:x}  program headers: {phnum}  sections: {shnum}")
    w(f"original image end: 0x{orig_end:x}")
    w("\n## Segments\n")
    w("| # | type | flags | file off | vaddr | filesz | memsz |")
    w("|---|---|---|---|---|---|---|")
    for i, p in enumerate(phdrs):
        fl = "".join(c for c, m in (("R", 4), ("W", 2), ("X", 1)) if p["flags"] & m) or "-"
        w(f"| {i} | {PT.get(p['type'], hex(p['type']))} | {fl} | 0x{p['off']:x} | 0x{p['va']:x} | "
          f"0x{p['filesz']:x} | 0x{p['memsz']:x} |")
    w("\n## Sections\n")
    w("| # | name | type | addr | off | size |")
    w("|---|---|---|---|---|---|")
    for s in secs:
        w(f"| {s['index']} | {s['name']} | {SHT.get(s['type'], hex(s['type']))} | "
          f"0x{s['addr']:x} | 0x{s['off']:x} | 0x{s['size']:x} |")

    w("\n## Dynamic\n")
    w(f"- NEEDED: {', '.join(needed)}")
    w(f"- SONAME: {dstr_at(dyn[14][0]) if 14 in dyn else '-'}")
    w(f"- DT_INIT: 0x{dyn[12][0]:x} (section offset 0x{v2o(dyn[12][0]):x})")
    if 25 in dyn:
        w(f"- DT_INIT_ARRAY: 0x{dyn[25][0]:x} entries={dyn.get(27, [0])[0] // 8}")
    w(f"- DT_FLAGS_1: {dyn.get(0x6FFFFFFB, ['-'])[0]}")
    w(f"- BIND_NOW: {'yes' if 24 in dyn else 'no'}")

    w("\n## Dynamic symbol table\n")
    w(f"- entries: {n_sym}  undefined: {und}  defined: {defined}")
    w(f"- sh_info (first global): {ds['info']}")
    w(f"- shndx histogram: {dict(sorted(shndx_hist.items()))}")
    w(f"- defined symbols with shndx >= {shnum}: {len(bad_ndx)}")
    for _, nm, ndx, val, sz in bad_ndx[:10]:
        w(f"  - {nm} shndx={ndx} value=0x{val:x} size={sz}")

    w("\n## Appended region\n")
    for i, p in enumerate(appended):
        w(f"- LOAD @ file 0x{p['off']:x} -> vaddr 0x{p['va']:x} filesz 0x{p['filesz']:x} "
          f"memsz 0x{p['memsz']:x} flags={p['flags']}")
    w(f"- total grafted file bytes: {grafted_bytes:,} across {len(appended)} LOADs")
    w(f"- DT_INIT inside grafted region: "
      f"{bool(appended) and appended[0]['va'] <= dyn[12][0] < max(p['va'] + p['memsz'] for p in appended)}")
    w("\n### Strings in grafted region\n")
    for s in stub_strings:
        w(f"- `{s}`")

    w("\n## Hook / anti-cheat references\n")
    w(f"- ELF_HOOK_*: {len(hooks)}")
    for h in hooks:
        w(f"  - {h}")
    w(f"- AnoSDK*: {len(ano)}")
    for a in ano[:15]:
        w(f"  - {a}")

    w("\n## Anomalies\n")
    w(f"- sections not covered by any LOAD: {orphan_secs}")
    w(f"- .text entropy: {ent(0x1000)} ; .text@entry entropy: {ent(entry)} ; "
      f"tail-of-image entropy: {ent(orig_end - (1 << 20))}")
    w(f"- section header table at 0x{shoff:x} ({shnum} x {shesz}), file size 0x{len(d):x}")

    with open(os.path.join(OUT, "elf_report.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    summary = dict(size=len(d), entry=hex(entry), phnum=phnum, shnum=shnum,
                   orig_end=hex(orig_end), needed=needed,
                   dt_init=hex(dyn[12][0]), init_in_stub=bool(appended),
                   dynsym=dict(total=n_sym, undef=und, defined=defined, sh_info=ds["info"],
                               bad_shndx=len(bad_ndx), hist=shndx_hist),
                   appended=[{k: hex(v) for k, v in p.items() if k in ("off", "va", "filesz", "memsz")}
                             for p in appended],
                   hooks=hooks, ano_imports=len(ano), orphan_sections=orphan_secs,
                   stub_strings=stub_strings)
    with open(os.path.join(OUT, "elf_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps({k: summary[k] for k in ("size", "entry", "orig_end", "needed", "dt_init",
                                              "init_in_stub", "dynsym", "hooks", "orphan_sections")},
                     indent=2))
    print("stub strings:", len(stub_strings), "appended segs:", len(appended))


if __name__ == "__main__":
    main()
