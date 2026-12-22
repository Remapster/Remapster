# Third-party code in tools/mapgen

These are build-time tools. None of this code is part of the Windower addon, and nothing here comes from LandSandBoat.

| file | origin | licence |
|---|---|---|
| `collision.py` | Ported from GordianXI (https://github.com/GordianXI/GordianXI) through the Remapster SVG POC's `mzb.py`: the key table search, the ZoneDef XOR pass and the collision triangle decoder. The file header lists the GordianXI sources. | MIT, Copyright (c) 2026 GordianXI Team. The full notice is in the file header. |
| `mmb.py` | Ported from GordianXI (https://github.com/GordianXI/GordianXI): the zone mesh decryption and parser (`ZoneMeshDecoder.cs`), the ZoneDef name unmasking, placement list and TRS matrix (`ZoneDefDecoder.cs`), template registration and LOD resolution (`ZoneMeshTemplates.cs`, `ZoneDefDecoder.cs`) and the texture decoder (`TextureDecoder.cs`). The file header lists the sources. `texture.py`, which renders what it decodes, is our code; its alpha test follows GordianXI's terrain shader. | MIT, Copyright (c) 2026 GordianXI Team. The full notice is in the file header. |
| Recast (`build/third_party/recastnavigation/`, not in the repo) | recastnavigation v1.6.0 (https://github.com/recastnavigation/recastnavigation), fetched by `python -m tools.mapgen build-recast` and checked against the SHA-256 pinned in `bake.py`. Only `Recast/` and `License.txt` are extracted. | Zlib, Copyright (c) 2009 Mikko Mononen. The licence ships in the tarball. |
| zig (PyPI `ziglang`, not in the repo) | The C++ compiler of `build-recast` where `$CXX` is not set, pinned in `downloads.py` and run through uv from uv's cache. `bake` links zig's libc++ statically; `bake` is a build tool and is never shipped. | MIT (zig); clang and libc++ Apache-2.0 with LLVM exceptions, which ask nothing of a compiled program. |
| librsvg and its libraries (`build/third_party/librsvg/`, not in the repo) | conda-forge's builds of librsvg 2.62.4, cairo, pango, harfbuzz, fontconfig, glib and the rest that `librsvg.lock.json` names, fetched by `mg install rsvg` and checked against the SHA-256 there. Only `rsvg-convert` of their programs is unpacked. | Each package's own: librsvg LGPL-2.1-or-later, cairo LGPL-2.1 or MPL-1.1, pango and glib LGPL-2.1-or-later, harfbuzz and fontconfig MIT-style, and so on. Every package carries its licence in `info/licenses/`; mg does not unpack those, the `.conda` files in `build/third_party/downloads/` keep them. |
| The fonts Crimson Pro and Uncial Antiqua (not in the repo) | Google Fonts (github.com/google/fonts at the commit pinned in `downloads.py`), installed for the user by `mg install fonts`. | SIL Open Font License 1.1. |
| `recast/bake.cpp` | Our code. It links the fetched Recast sources into `build/third_party/bin/bake`. | This repository's licence. |

Bundles built with the GordianXI port carry the tag `tool:gordianxi-mit` in `frame.json` `tiers` (SPEC.md section 3).

Bundles built with Recast also carry `tool:recast`. Recast is never vendored, committed or shipped.
