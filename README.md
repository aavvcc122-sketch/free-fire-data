# Free Fire data

Extracted Unity IL2CPP metadata for a Garena Free Fire build (`com.dts.freefireth`,
pre-live channel, `BuildOutput_PRELive_astc/FFVersion/br_latest`).

Built by parsing `global-metadata.dat` (layout v31) and `libil2cpp.so` (ELF64 AArch64).
The original binaries are not included: the `.so` is 184 MB and exceeds GitHub's
100 MB per-file limit, and neither file is redistributed here.

## Contents

| Path | Contents |
|---|---|
| `analysis/REPORT.md` | Full 15-section report: identity, layout, assemblies, namespaces, ELF, packer stub |
| `analysis/out/summary.json` | Metadata totals and section map |
| `analysis/out/header.tsv` | 31 metadata sections: offset, size, end |
| `analysis/out/assemblies.tsv` | 56 assemblies with type/method/field counts |
| `analysis/out/namespaces.tsv` | 298 namespaces with type counts |
| `analysis/out/types.tsv` | 43,627 types |
| `analysis/out/methods.tsv.gz` | 336,329 methods |
| `analysis/out/string_literals.txt` | 51,009 string literals |
| `analysis/out/urls.txt`, `domains.txt` | Endpoints found in literals |
| `analysis/out/elf_report.md` | Segments, sections, dynamic tags, symbol table |
| `analysis/tools/` | Read-only parsers used to produce the above |

## Provenance

- `libil2cpp.so` — 184,044,016 B, sha256 `bf70daa86a1c0224b6e0191918a7912829615858f31eb2c4fd644d020effbdff`
- `global-metadata.dat` — 56,970,552 B, sha256 `b5c17097aff9a98563d16a6ad6fe81f09879264b1bc5c4643f40f8d7d129422f`

Totals were cross-checked against the metadata section sizes: types 43,627,
methods 336,329, fields 475,641 all divide exactly by their record sizes.

This repository is private. The contents are proprietary to Garena; do not
redistribute or make public without checking the applicable terms.
