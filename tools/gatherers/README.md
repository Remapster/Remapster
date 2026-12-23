# Icon gatherers

Scripts that place Remapster map markers from game data, following the rules in [`docs/icons/entity-rules.yaml`](../../docs/icons/entity-rules.yaml). Re-running them picks up new entities and moved positions without hand placement. They write to a separate folder and never touch the hand-placed markers in `addons/remapster/metadata/zones/`.

Two gatherers exist so far:

| gatherer | icon keys | names from | positions from |
|---|---|---|---|
| `zonelines` | `zone` | RID boxes in the zone model DAT | the same RID boxes (client only) |
| `travel` | `homepoint*`, `survival_guide`, `waypoint*`, `protowaypoint`, `unity_junction`, `eschan_portal*`, `verdical_conflux*`, `geomagnetic_fount` | entity-name DATs | live captures; LandSandBoat only with `--allow-lsb` |

The `verdical_conflux` keys are spelled that way on purpose. Don't rename them.

## Running

From the repo root:

```sh
python3 -m tools.gatherers                         # every zone with addons/remapster/metadata/zones/<zone>.json, client data only
python3 -m tools.gatherers --zones 230,100-110 --icons 'homepoint_*' zone --dry-run
python3 -m tools.gatherers --allow-lsb ~/src/lsb   # adds LSB positions; writes to build/gatherers-lsb/
python3 -m unittest discover -s tools/gatherers/tests -t .
```

| option | meaning |
|---|---|
| `--zones` | zone ids and ranges (`230,235,100-110`). Default: every zone that has a Remapster zone file. |
| `--icons` | icon keys or globs. Default: every key the chosen gatherers handle. |
| `--gatherers` | `zonelines,travel` (default both). |
| `--out` | output folder. Default `addons/remapster/metadata/generated`, or `build/gatherers-lsb` with `--allow-lsb`. |
| `--dry-run` | print the totals, write nothing. |
| `--client` | the FFXI install folder (read-only). Default: `$FFXI_DIR`, else `ffxi_dir` in `local.settings.json` (`dat.install_root`). |
| `--captures` | live capture files or folders. Default `addons/remapster/metadata/captures/` if it exists. |
| `--allow-lsb` | path to a LandSandBoat checkout you cloned yourself. Adds `npcs.yaml` positions as the last source. |
| `--tolerance`, `--pair-radius` | validation thresholds in map px (40 and 250). |
| `-v` | log what each source loads. |

A run writes `<out>/markers/<zone>.json` for every zone with a result, plus `<out>/report.md`. A run with `--icons` or `--zones` writes only what it covers, so point partial runs at another `--out`.

Dependencies: Python 3.8+ and PyYAML (`pip install pyyaml`, or `uv run --with pyyaml python3 -m tools.gatherers`). Nothing else.

## Data sources and tiers

The owner's policy (2026-12-14) is to depend on neither LandSandBoat (LSB) nor GordianXI. Every marker records the tier and source that produced it:

| tier | source | what it gives | used by |
|---|---|---|---|
| `own` | `dat_rid` | RID boxes of the zone model DAT (`100 + zone`, `83891 + zone - 256`): position, id, linked id | zonelines |
| `own` | `dat_name` | entity names and ids (`6720 + zone`, `86235 + zone`). No positions. | travel |
| `own` | client map records | `FFXiMain.dll` map table: scale and offsets per (zone, map id) | projection |
| `own` | `live_capture` | entity positions captured in game (format below) | travel |
| `fallback_2` | `lsb_npc_at` | LSB `data/zones/*/npcs.yaml` `at`, joined to the DAT by name within the zone | travel, only with `--allow-lsb` |

All DAT and DLL reading is Remapster's own code ([`dat.py`](dat.py)), written from the format notes in `docs/`. No `fallback_1` source (ported LSB or GordianXI code) is used.

LSB-derived output must never be committed. `--allow-lsb` refuses an `--out` inside the repo unless it is under `build/`, and `build/` is gitignored. Use a fresh checkout outside the repo, for example `git clone --depth 1 -b base https://github.com/LandSandBoat/server "$(mktemp -d)/server"`, and delete it afterwards.

## What is client-only today

- Zone lines: fully client-only. A RID `z` box whose linked id names a box in another zone is an exit, and that zone is the destination. Boxes of one exit within 30 yalms of each other merge into one marker. Every exit gets the key `zone`: one-way direction (`zone_to`, `zone_from`) and the numbers (`zone_1`...) are editorial and hand-picked (owner, 2026-12-14). The RID could not decide direction anyway, since it misses one-way lines the server enforces (West Ronfaure and Bostaunieux Oubliette have boxes both ways).
- Travel network: names and ids are client-only, positions are not. Retail DATs have no NPC positions, so every travel entity needs a live capture, or LSB at build time. The DAT also lists all five Home Point slots in 67 zones whether they exist or not. Only a capture (or LSB) shows which slots are real.

## Live capture format

The Windower addon [`addons/remapster_capture`](../../addons/remapster_capture/README.md) writes these files, to its own `data/captures/<zone>.json`; copy them to `addons/remapster/metadata/captures/` or pass `--captures`. They are tier `own`. A capture joins its DAT entity by `(zone, id)`. When several captures hold the same entity, the newest `captured_at` wins.

```json
{
  "format": "remapster-capture/1",
  "client_version": "2026-11-27",
  "captured_by": "addon name and version",
  "entities": [
    {"zone": 230, "id": 17719431, "index": 135, "name": "Home Point #1",
     "x": -85.47, "y": -66.45, "z": 1.0, "map_id": 0, "model": 51, "spawn_type": 2,
     "captured_at": "2026-12-14T10:00:00Z"}
  ]
}
```

| field | meaning |
|---|---|
| `zone`, `id`, `index` | zone id, full entity id (`0x01000000 \| zone << 12 \| index`), index |
| `name` | name as the client shows it. The gatherer warns when it differs from the DAT. |
| `x`, `y`, `z` | Windower axes: x east, y north, z height (raw client value, negative is up) |
| `map_id` | `windower.ffxi.get_map_data(index)` map id. It picks the floor in multi-map zones. |
| `model`, `spawn_type` | from the mob array. `spawn_type` 2 or 34 for NPCs. |
| `captured_at` | ISO 8601 UTC time |

Every field is required. [`tests/data/sample_capture.json`](tests/data/sample_capture.json) is a hand-made sample for the tests, not a real capture.

## Floor and pixel conversion

Mirrors the runtime ([`addons/remapster/mapping/map.lua`](../../addons/remapster/mapping/map.lua)):

1. Floor: the capture's `map_id` matched to a zone map's `id`, then the zone file's `bounds` boxes, then a single-map zone's only map, then `addons/remapster/metadata/bounds.json` boxes by list order (community data and a guess). Otherwise the marker is left unplaced with the reason.
2. Pixels: a zone `bounds` box transform if the point is inside one, else the client map record (`px = scale/5 * x - off_x`, `py = -scale/5 * north - off_y`, times 4 for 2048 art), else a `bounds.json` transform.

Markers that project off the map image or have no known floor go to `unplaced` with the reason.

## Output format

`addons/remapster/metadata/generated/markers/<zone>.json` (client-only runs, committed) or `build/gatherers-lsb/markers/<zone>.json` (LSB runs, never committed):

```json
{
  "zone": 230,
  "generator": "tools/gatherers",
  "tiers": ["own"],                       // tiers of the placed markers
  "inputs": {"client_tables": "2026-11-27", "captures": [], "lsb": null},
  "maps": [
    {"markers": [
      {"marker": "zone", "x": 1152, "y": 903, "click": "transition", "zone": 231,
       "rule": "zone", "gatherer": "zonelines", "tier": "own", "source": "dat_rid", "ref": "z6e4->231/z6f1",
       "world": {"x": 0.013, "y": 57.965, "z": -8.469}, "floor": "single map", "projection": "client map record 230/0"}
    ]}
  ],
  "unplaced": [
    {"marker": "homepoint_1", "gatherer": "travel", "reason": "no position from live_capture",
     "entity": {"id": 17719431, "index": 135, "name": "Home Point #1"}}
  ]
}
```

`maps[]` has the same order and length as the zone file's `maps[]`. A marker entry starts with the fields the runtime reads from `addons/remapster/metadata/zones` (`marker`, `x`, `y`, and `click`/`zone`/`map` for transitions). The provenance fields after them are ignored by the runtime. `map` is the destination floor, set when the destination zone has several maps and the landing box picks one. `inputs.client_tables` is the date of the client's `VTABLE.DAT` and stands in for the client version. Each entry sits on its own line, so a re-run diffs per marker.

The addon does not read these files yet; mapgen does, for the markers of a map's ornaments (`tools/mapgen/features.py`). Merging them into the addon's zone files is a later step, and it follows the owner's rule (2026-12-14): a hand-placed marker keeps its position and key. A generated marker only adds what has no hand-placed partner (the report's `new`). The report's pairing is how a merge tells the two apart.

## Validation report

`report.md` compares generated markers with the hand-placed ones of the same icon family, zone and map. Pairs form greedily by distance:

- matched: within `--tolerance` px (2048 space)
- moved: paired, but farther away (up to `--pair-radius`). The hand-placed position wins at merge.
- missing: hand-placed, no generated partner
- new: generated, no hand-placed partner

All zone-line keys form one family and also pair on the destination zone. Because zone-line numbers and direction are hand-picked, a generated `zone` pairs with `zone_1`, `zone_to` or `zone_from` without being flagged. Outside that family, a matched pair whose keys differ is listed. Unplaced entities are listed per zone with the reason.

Zone-line "moved" results are mostly the art's convention: the icon sits at the edge of the drawn path, up to about 60 yalms from the trigger box. In towns that is 100-200 px.

## Code

| file | role |
|---|---|
| [`dat.py`](dat.py) | VTABLE/FTABLE resolver, entity-name lists, RID chunks, map records |
| [`rules.py`](rules.py) | loads `entity-rules.yaml`; name/zone/pick matching |
| [`positions.py`](positions.py) | position sources (live capture, LSB) and the ordered position layer |
| [`maps.py`](maps.py) | Remapster zone files, floor choice, world to pixel conversion |
| [`gatherers.py`](gatherers.py) | `zonelines` and `travel` |
| [`output.py`](output.py), [`report.py`](report.py) | generated files and the validation report |
| [`cli.py`](cli.py) | the command line |

New gatherers add a function to `gatherers.py` and an entry to `GATHERERS` in `cli.py`.
