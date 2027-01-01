# Icon gatherers

Scripts that place Remapster map markers from game data, following the rules in [`docs/icons/entity-rules.yaml`](../../docs/icons/entity-rules.yaml). Re-running them picks up new entities and moved positions without hand placement. They write files of their own, `zones/<zone>/exits.generated.json` and `markers.generated.json` ([docs/zone-data.md](../../docs/zone-data.md)), and never touch the hand-placed `markers.json` and `exits.json`.

Two gatherers exist so far:

| gatherer | icon keys | names from | positions from |
|---|---|---|---|
| `zonelines` | `zone` | RID boxes in the zone model DAT | the same RID boxes (client only) |
| `travel` | `homepoint*`, `survival_guide`, `waypoint*`, `protowaypoint`, `unity_junction`, `eschan_portal*`, `verdical_conflux*`, `geomagnetic_fount` | entity-name DATs | live captures; LandSandBoat only with `--allow-lsb` |

The `verdical_conflux` keys are spelled that way on purpose. Don't rename them.

## Running

From the repo root:

```sh
python3 -m tools.gatherers                         # every zone, client data only
python3 -m tools.gatherers --zones 230,100-110 --icons 'homepoint_*' zone --dry-run
python3 -m tools.gatherers --allow-lsb ~/src/lsb   # adds LSB positions; writes to build/gatherers-lsb/
./mgpy -m unittest discover -s tools/gatherers/tests -t .
```

| option | meaning |
|---|---|
| `--zones` | zone ids and ranges (`230,235,100-110`). Default: every zone of `zones/world.json`. |
| `--icons` | icon keys or globs. Default: every key the chosen gatherers handle. |
| `--gatherers` | `zonelines,travel` (default both). |
| `--out` | output folder, one folder a zone in it. Default `zones`, or `build/gatherers-lsb` with `--allow-lsb`. |
| `--report` | the report. Default `build/gatherers-report.md`, or `report.md` in the folder of `--out`. |
| `--dry-run` | print the totals, write nothing. |
| `--client` | the FFXI install folder (read-only). Default: `$FFXI_DIR`, else `ffxi_dir` in `local.settings.json` (`dat.install_root`). |
| `--captures` | live capture files (`.json`, `.txt`) or folders. Default `tools/gatherers/captures/` if it exists. |
| `--allow-lsb` | path to a LandSandBoat checkout you cloned yourself. Adds `npcs.yaml` positions as the last source. |
| `--tolerance`, `--pair-radius` | validation thresholds in map px (40 and 250). |
| `-v` | log what each source loads. |

A run writes the files of every zone it covers, removes one that has nothing any more, and writes the report. It replaces a file as a whole, so a run with `--icons` or `--gatherers` needs another `--out`; into `zones` it is refused.

Dependencies: Python 3.8+ and PyYAML (`pip install pyyaml`, or `uv run --with pyyaml python3 -m tools.gatherers`). Nothing else. The tests and `moving.py` also need mapgen's packages, which `./mgpy` brings.

## Moving things

`./mgpy -m tools.gatherers.moving [ZONE ...]` is a tool of its own. It writes `zones/<zone>/moving.generated.json`, the place of each door that the zone's `moving.json` names ([docs/zone-data.md](../../docs/zone-data.md#moving-things)), from the RID boxes. A door is on a map when floor of its heightmap, at a height that the box has, covers more than 5 percent of the ground from the box to 2.5 yalms around it. The tool stops for a door that the game's files do not have or that lies on no map, unless `moving.json` gives its `maps`. `--list` prints every door (`_`) and lift (`@`) of the zones instead, with size and maps.

## What players still need to record

`python3 -m tools.gatherers.missing <folder of the addon>/missing.lua` writes the list that [remapster_capture](https://github.com/Remapster/remapster_capture) shows to players: for each zone the names of the things that we have no good position of, and how many there are. The names are from the client, and the hand-placed markers say which of them are really there, and how often. [`missing.py`](missing.py) has the kinds and why others are left out. The list has no ids and no positions.

Run it again after an update of the game, and when `markers.generated.json` files were added, and commit the result in the addon's repository.

## Data sources and tiers

The owner's policy (2026-12-14) is to depend on neither LandSandBoat (LSB) nor GordianXI. Every marker records the tier and source that produced it:

| tier | source | what it gives | used by |
|---|---|---|---|
| `own` | `dat_rid` | RID boxes of the zone model DAT (`100 + zone`, `83891 + zone - 256`): position, id, linked id | zonelines |
| `own` | `dat_name` | entity names and ids (`6720 + zone`, `86235 + zone`). No positions. | travel |
| `own` | client map records | `FFXiMain.dll` map table: scale and offsets per (zone, map id) | projection |
| `own` | maps of our own | `zones/<zone>/geometry_patch.json`: the same numbers for a map that the game does not have, such as 9/105. A place is on one only by a box of `floors.json` | projection |
| `own` | `live_capture` | entity positions captured in game (format below) | travel |
| `fallback_2` | `lsb_npc_at` | LSB `data/zones/*/npcs.yaml` `at`, joined to the DAT by name within the zone | travel, only with `--allow-lsb` |

All DAT and DLL reading is Remapster's own code ([`dat.py`](dat.py)), written from the format notes in `docs/`. No `fallback_1` source (ported LSB or GordianXI code) is used.

LSB-derived output must never be committed. `--allow-lsb` refuses an `--out` inside the repo unless it is under `build/`, and `build/` is gitignored. Use a fresh checkout outside the repo, for example `git clone --depth 1 -b base https://github.com/LandSandBoat/server "$(mktemp -d)/server"`, and delete it afterwards.

## What is client-only today

- Zone lines: fully client-only. A RID `z` box whose linked id names a box in another zone is an exit, and that zone is the destination. Boxes of one exit within 30 yalms of each other merge into one marker. Every exit gets the key `zone`: one-way direction (`zone_to`, `zone_from`) and the numbers (`zone_1`...) are editorial and hand-picked (owner, 2026-12-14). The RID could not decide direction anyway, since it misses one-way lines the server enforces (West Ronfaure and Bostaunieux Oubliette have boxes both ways).
- Travel network: names and ids are client-only, positions are not. Retail DATs have no NPC positions, so every travel entity needs a live capture, or LSB at build time. The DAT also lists all five Home Point slots in 67 zones whether they exist or not. Only a capture (or LSB) shows which slots are real.

## Live capture format

Our addon [remapster_capture](https://github.com/Remapster/remapster_capture), for Windower 4 and Ashita v4, records such positions. Two formats are read:

- `.txt`, [`remapster-capture/2`](https://github.com/Remapster/remapster_capture/blob/master/FORMAT.md), which the addon writes since version 2. Only its NPCs and objects are used here. **What players send goes through [`tools/capturedb`](../capturedb/README.md) first**, whose export has the same format and only what several of them agree on.
- `.json`, `remapster-capture/1`, of the addon's first version, below.

Copy files in either format to `tools/gatherers/captures/` or pass `--captures`. They are tier `own`. A capture joins its DAT entity by `(zone, id)`. When several captures hold the same entity, the newest one wins, also within a file: the things that these gatherers look for stand in one place.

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
| `map_id` | `windower.ffxi.get_map_data(index)` map id. It picks the map in a zone with several. |
| `model`, `spawn_type` | from the mob array. `spawn_type` 2 or 34 for NPCs. |
| `captured_at` | ISO 8601 UTC time |

Every field is required in this format. [`tests/data/sample_capture.json`](tests/data/sample_capture.json) is a hand-made sample for the tests, not a real capture.

## Which map

1. The capture's `map_id`.
2. The boxes of the zone's `floors.json`.
3. The only map of the zone.
4. The boxes in [`bounds.json`](bounds.json), when all that hold the place are of one map. They are from the old addon's `metadata/bounds.json`, made in the community mapping effort for it, by the game's number of the map, and only for zones with several maps. They are under [the licence of the art](../../ART-LICENCE.md). They are a help to choose a map; no position comes from them. The numbers were checked on 2026-12-26 against the floor the game itself keeps for each map (the map id in its collision, as `box_map_id` in `tools/mapgen/check.py` reads it), and a few boxes round single exits were added from it.

A place that none of these settles, or that is off the map by the client's record, is written with `map: null` and the reason in `map_by`.

## Output

`zones/<zone>/exits.generated.json`, and `markers.generated.json` for what is no exit. [docs/zone-data.md](../../docs/zone-data.md) has the fields. The positions are the world's, not pixels, so they hold for every drawing of the map. An exit's `to` has a `map` when the place it leads to is on a known map. `inputs.client_tables` is the date of the client's `VTABLE.DAT` and stands in for the client version.

An entity without a position, such as a home point nobody has captured, is only in the report.

The map pack (`tools/addon`) and mapgen (`tools/mapgen/features.py`) read these files. Both follow the owner's rule (2026-12-14): a hand-placed marker keeps its position and key, and a generated one only adds what has no hand-placed partner (the report's `new`).

## Validation report

The report compares generated markers with the hand-placed ones of the same icon family, zone and map. Pairs form greedily by distance:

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
| [`maps.py`](maps.py) | which map a place is on, world to pixel conversion |
| [`gatherers.py`](gatherers.py) | `zonelines` and `travel` |
| [`output.py`](output.py), [`report.py`](report.py) | the files of `zones/` and the validation report |
| [`cli.py`](cli.py) | the command line |
| [`moving.py`](moving.py) | the places of moving things |

New gatherers add a function to `gatherers.py` and, in `cli.py`, an entry to `GATHERERS` and a call in `main()`.
