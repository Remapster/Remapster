# Third-party code in tools/mapgen

These are build-time tools. None of this code is part of the Windower addon, and nothing here comes from LandSandBoat.

| file | origin | licence |
|---|---|---|
| `collision.py` | Ported from GordianXI (https://github.com/GordianXI/GordianXI) through the Remapster SVG POC's `mzb.py`: the key table search, the ZoneDef XOR pass and the collision triangle decoder. The file header lists the GordianXI sources. | MIT, Copyright (c) 2026 GordianXI Team. The full notice is in the file header. |
| `mmb.py` | Ported from GordianXI (https://github.com/GordianXI/GordianXI): the zone mesh decryption and parser (`ZoneMeshDecoder.cs`), the ZoneDef name unmasking, placement list and TRS matrix (`ZoneDefDecoder.cs`), template registration and LOD resolution (`ZoneMeshTemplates.cs`, `ZoneDefDecoder.cs`) and the texture decoder (`TextureDecoder.cs`). The file header lists the sources. `texture.py`, which renders what it decodes, is our code; its alpha test follows GordianXI's terrain shader. | MIT, Copyright (c) 2026 GordianXI Team. The full notice is in the file header. |
| Recast (`build/third_party/recastnavigation/`, not in the repo) | recastnavigation v1.6.0 (https://github.com/recastnavigation/recastnavigation), fetched by `python -m tools.mapgen build-recast` and checked against the SHA-256 pinned in `bake.py`. Only `Recast/` and `License.txt` are extracted. | Zlib, Copyright (c) 2009 Mikko Mononen. The licence ships in the tarball. |
| `recast/bake.cpp` | Our code. It links the fetched Recast sources into `build/third_party/bin/bake`. | This repository's licence. |

Bundles built with the GordianXI port carry the tag `tool:gordianxi-mit` in `frame.json` `tiers` (SPEC.md section 3).

Bundles built with Recast also carry `tool:recast`. Recast is never vendored, committed or shipped.
