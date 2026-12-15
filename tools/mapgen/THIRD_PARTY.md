# Third-party code in tools/mapgen

These are build-time tools. None of this code is part of the Windower addon, and nothing here comes from LandSandBoat.

| file | origin | licence |
|---|---|---|
| `collision.py` | Ported from GordianXI (https://github.com/GordianXI/GordianXI) through the Remapster SVG POC's `mzb.py`: the key table search, the ZoneDef XOR pass and the collision triangle decoder. The file header lists the GordianXI sources. | MIT, Copyright (c) 2026 GordianXI Team. The full notice is in the file header. |

Bundles built with these tools carry the tag `tool:gordianxi-mit` in `frame.json` `tiers` (SPEC.md section 3).

Recast (build step 2) will be fetched into `build/third_party/` at build time. It is never vendored or shipped.
