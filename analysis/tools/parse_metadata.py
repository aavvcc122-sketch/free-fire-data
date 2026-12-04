#!/usr/bin/env python3
"""Read-only extraction of Unity IL2CPP global-metadata.dat (layout v31).

Writes TSV/JSON inventories into analysis/out/.  Does not modify the inputs.
"""
import gzip
import json
import os
import re
import struct
from collections import Counter

MD = "/vercel/sandbox/uploads/c11a2db1-7b6e-4a23-b8de-0801bbfb27c2/original/global-metadata.dat"
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out"))

PAIRS = [
    "stringLiteral", "stringLiteralData", "string", "events", "properties",
    "methods", "parameterDefaultValues", "fieldDefaultValues",
    "fieldAndParameterDefaultValueData", "fieldMarshaledSizes", "parameters",
    "fields", "genericParameters", "genericParameterConstraints",
    "genericContainers", "nestedTypes", "interfaces", "vtableMethods",
    "interfaceOffsets", "typeDefinitions", "images", "assemblies", "fieldRefs",
    "referencedAssemblies", "attributeData", "attributeDataRange",
    "unresolvedVirtualCallParameterTypes", "unresolvedVirtualCallParameterRanges",
    "windowsRuntimeTypeNames", "windowsRuntimeStrings", "exportedTypeDefinitions",
]

SZ_TYPE, SZ_METHOD, SZ_FIELD, SZ_IMAGE, SZ_ASM = 88, 40, 12, 40, 64
SZ_PROP, SZ_EVENT = 20, 24


def main() -> None:
    d = open(MD, "rb").read()
    os.makedirs(OUT, exist_ok=True)

    sanity, version = struct.unpack_from("<Ii", d, 0)
    sec, off = {}, 8
    for name in PAIRS:
        o, s = struct.unpack_from("<Ii", d, off)
        sec[name] = (o, s)
        off += 8
    assert off == 0x100, off

    so, ss = sec["string"]
    heap = d[so:so + ss]

    def s(i):
        if i < 0 or i >= ss:
            return ""
        e = heap.find(b"\0", i)
        return heap[i:e].decode("utf-8", "replace")

    # ---- assemblies -------------------------------------------------------
    ao, asz = sec["assemblies"]
    asms = []
    for i in range(asz // SZ_ASM):
        b = d[ao + i * SZ_ASM: ao + (i + 1) * SZ_ASM]
        image_i, token = struct.unpack_from("<iI", b, 0)
        name_i = struct.unpack_from("<i", b, 8)[0]
        asms.append({"index": i, "name": s(name_i), "image": image_i,
                     "token": f"0x{token:08x}"})

    # ---- images -----------------------------------------------------------
    io, isz = sec["images"]
    images, type_to_img = [], {}
    for i in range(isz // SZ_IMAGE):
        b = d[io + i * SZ_IMAGE: io + (i + 1) * SZ_IMAGE]
        (name_i, asm_i, tstart, tcount, estart, ecount, ep, tok,
         castart, cacount) = struct.unpack_from("<iiiIiIiIiI", b, 0)
        images.append({
            "index": i, "name": s(name_i), "assembly": asm_i,
            "type_start": tstart, "type_count": tcount,
            "entry_point_index": ep & 0xFFFFFFFF, "token": f"0x{tok:08x}",
            "custom_attributes": cacount,
        })
        for t in range(tstart, tstart + tcount):
            type_to_img[t] = i

    # ---- types ------------------------------------------------------------
    to, tsz = sec["typeDefinitions"]
    n_type = tsz // SZ_TYPE
    types = []
    for i in range(n_type):
        b = d[to + i * SZ_TYPE: to + (i + 1) * SZ_TYPE]
        ni, nsi, byval, dt, parent, elem, gc, flags = struct.unpack_from("<8i", b, 0)
        fs, ms, es, ps, nts, ifs, vs, ios = struct.unpack_from("<8i", b, 32)
        mc, pc, fc, ec, ntc, vc, ic, ioc = struct.unpack_from("<8H", b, 64)
        bitfield, tok = struct.unpack_from("<II", b, 80)
        types.append({
            "index": i, "name": s(ni), "namespace": s(nsi),
            "image": type_to_img.get(i, -1), "flags": flags,
            "method_start": ms, "method_count": mc,
            "field_start": fs, "field_count": fc,
            "property_count": pc, "event_count": ec, "nested_count": ntc,
            "parent": parent, "token": tok,
        })

    # ---- methods ----------------------------------------------------------
    mo, msz = sec["methods"]
    n_meth = msz // SZ_METHOD
    assert n_meth == sum(t["method_count"] for t in types), (n_meth, sum(t["method_count"] for t in types))

    img_name = [im["name"] for im in images]

    def full_type(t):
        return f"{t['namespace']}.{t['name']}" if t["namespace"] else t["name"]

    # ---- write inventories ------------------------------------------------
    with open(os.path.join(OUT, "header.tsv"), "w") as f:
        f.write("section\toffset\tsize\tend\n")
        f.write(f"sanity\t0\t4\t0x{sanity:08x}\n")
        f.write(f"version\t4\t4\t{version}\n")
        for name in PAIRS:
            o, sz = sec[name]
            f.write(f"{name}\t{o}\t{sz}\t{o + sz}\n")

    agg = {i: {"t": 0, "m": 0, "f": 0} for i in range(len(images))}
    for t in types:
        a = agg.get(t["image"])
        if a:
            a["t"] += 1
            a["m"] += t["method_count"]
            a["f"] += t["field_count"]

    with open(os.path.join(OUT, "assemblies.tsv"), "w") as f:
        f.write("assembly\tasm_token\ttypes\tmethods\tfields\n")
        for im in images:
            a = agg[im["index"]]
            asm = asms[im["assembly"]] if 0 <= im["assembly"] < len(asms) else None
            f.write("\t".join([
                im["name"], asm["token"] if asm else "", str(a["t"]), str(a["m"]), str(a["f"]),
            ]) + "\n")

    with open(os.path.join(OUT, "types.tsv"), "w") as f:
        f.write("assembly\tnamespace\ttype\tmethods\tfields\tproperties\tflags\ttoken\n")
        for t in types:
            f.write("\t".join([
                img_name[t["image"]] if 0 <= t["image"] < len(img_name) else "",
                t["namespace"], t["name"], str(t["method_count"]),
                str(t["field_count"]), str(t["property_count"]),
                f"0x{t['flags']:08x}", f"0x{t['token']:08x}",
            ]) + "\n")

    with gzip.open(os.path.join(OUT, "methods.tsv.gz"), "wt") as f:
        f.write("assembly\ttype\tmethod\tparams\ttoken\n")
        for t in types:
            ms, mc = t["method_start"], t["method_count"]
            if not mc:
                continue
            tn = full_type(t)
            aname = img_name[t["image"]] if 0 <= t["image"] < len(img_name) else ""
            for k in range(mc):
                b = d[mo + (ms + k) * SZ_METHOD: mo + (ms + k + 1) * SZ_METHOD]
                mni = struct.unpack_from("<I", b, 0)[0]
                tok = struct.unpack_from("<I", b, 20)[0]
                pc = struct.unpack_from("<H", b, 30)[0]
                f.write(f"{aname}\t{tn}\t{s(mni)}\t{pc}\t0x{tok:08x}\n")

    # ---- literals ---------------------------------------------------------
    lo, lsz = sec["stringLiteral"]
    ldo, ldsz = sec["stringLiteralData"]
    lits = []
    for i in range(lsz // 8):
        ln, li = struct.unpack_from("<Ii", d, lo + i * 8)
        if 0 <= li <= ldsz and 0 <= ln <= ldsz - li:
            lits.append(d[ldo + li: ldo + li + ln])

    def esc(b):
        out = []
        for c in b:
            if c == 92:
                out.append("\\\\")
            elif c == 9:
                out.append("\\t")
            elif c == 10:
                out.append("\\n")
            elif c == 13:
                out.append("\\r")
            elif 32 <= c < 127:
                out.append(chr(c))
            else:
                out.append(f"\\x{c:02x}")
        return "".join(out)

    with open(os.path.join(OUT, "string_literals.txt"), "w") as f:
        for b in lits:
            f.write(esc(b) + "\n")

    url_re = re.compile(rb"(?:https?|wss?)://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+")
    dom_re = re.compile(
        rb"\b[a-z0-9][a-z0-9-]{1,62}(?:\.[a-z0-9-]{1,62})*\.(?:com|net|org|io|sg|cn|gg|co|me|app|dev|xyz|info|biz)\b")
    urls, doms = set(), set()
    for b in lits:
        urls.update(m.decode("utf-8", "replace") for m in url_re.findall(b))
        doms.update(m.decode("utf-8", "replace") for m in dom_re.findall(b.lower()))

    with open(os.path.join(OUT, "urls.txt"), "w") as f:
        for u in sorted(urls):
            f.write(u + "\n")
    with open(os.path.join(OUT, "domains.txt"), "w") as f:
        for u in sorted(doms):
            f.write(u + "\n")

    nsc = Counter(t["namespace"] for t in types)
    with open(os.path.join(OUT, "namespaces.tsv"), "w") as f:
        f.write("namespace\ttypes\n")
        for ns, n in nsc.most_common():
            f.write(f"{ns or '<global>'}\t{n}\n")

    summary = {
        "sanity": f"0x{sanity:08x}", "version": version, "file_size": len(d),
        "sections": {k: {"offset": v[0], "size": v[1]} for k, v in sec.items()},
        "assemblies": len(images), "types": n_type, "methods": n_meth,
        "fields": sec["fields"][1] // SZ_FIELD,
        "properties": sec["properties"][1] // SZ_PROP,
        "events": sec["events"][1] // SZ_EVENT,
        "string_literals": len(lits),
        "string_heap_strings": heap.count(b"\0"),
        "namespaces": len(nsc), "urls": len(urls), "domains": len(doms),
        "entry_points": sorted({im["entry_point_index"] for im in images}),
        "empty_type_names": sum(1 for t in types if not t["name"]),
    }
    with open(os.path.join(OUT, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    print(json.dumps({k: v for k, v in summary.items() if k != "sections"}, indent=2))
    print("section count:", len(sec))


if __name__ == "__main__":
    main()
