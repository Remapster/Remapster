# remapster_capture

A Windower 4 addon that records where NPCs and objects stand, so Remapster's gatherers (`tools/gatherers`) can place travel markers from the owner's own captures instead of LandSandBoat. Retail DATs hold entity names and ids but no NPC positions. This addon fills that gap by walking around in game.

It writes `remapster-capture/1` JSON (defined in `tools/gatherers/README.md`, "Live capture format") to `data/captures/<zone>.json` inside the addon folder. It reads only the mob array, 0x00E packets and the client's `patch.cfg`, and it sends nothing anywhere.

## Install

Windower loads `addons/<name>/<name>.lua`, so this folder must sit directly under Windower's `addons` folder. Link it there so a `git pull` updates the addon:

```sh
# Linux / Wine (the owner's setup)
ln -s "$PWD/addons/remapster_capture" /path/to/ffxi-windower/drive_c/Windower/addons/remapster_capture
```

```bat
:: Windows, from the repo root
mklink /J "C:\Windower\addons\remapster_capture" "%CD%\addons\remapster_capture"
```

Copying the folder works too. Then in game:

```
//lua load remapster_capture
```

Add `lua load remapster_capture` to `Windower/scripts/init.txt` to load it on every start.

## Commands

`//rcap` or `//remapster_capture`:

| command | does |
|---|---|
| `status` | entities in this zone's file, new this visit, wanted coverage, session totals, filter, client version, how many entities have a `look` and how many 0x00E packets arrived, skipped spawn types |
| `skipped [type]` | entities of this zone with a spawn type that is not recorded: type, index, id, name, position and look |
| `missing` | wanted entities of this zone that have no capture yet, with key, name and index |
| `flush` | save every changed zone now |
| `filter all` | record every NPC and object (default) |
| `filter travel` | record only entities in the wanted list: ids from any zone, or a name that appears in it |
| `filter <pattern>` | record names matching a Lua pattern, case-insensitive, e.g. `filter ^survival` |
| `mobs` | toggle monsters (spawn type 16), off by default |
| `counter` | toggle the on-screen line `rcap  zone 246: 37 (+5)  wanted 2/5` |

Settings live in `data/settings.xml` (Windower's config lib): the four toggles above, `flush_interval` (60 s), `sweep_per_frame` (32), `client_version` and the counter's `display` position and font.

## What it records

- Every entity with spawn type 2 (NPC) or 34 (object), plus 16 (monster) when `mobs` is on. Players (1, and 13 for your own character) are never recorded. Other spawn types are counted per entity by `status` and listed by `skipped`, so a travel NPC with an unexpected type shows up there. Types seen in game so far:
  - 0: a slot the client has not filled in yet, for a second or two after zoning in or after an NPC spawns. These entities become type 2 or 34 and are recorded then; `status` counts them as "recorded after first reading as spawn type 0".
  - 130 (0x80 | 2): the airship in Port Jeuno (index 104, no name, look size 4 = ship model). It moves along its route, so it has no position worth a marker.
  - 16: monsters, while `mobs` is off.
- Entities with empty names are kept. They join the DAT by id, not by name.
- The zone comes from the entity id (`0x01000000 | zone << 12 | index`). An entity whose id names another zone than the one you are in is ignored, which drops stale mob-array entries while zoning.
- One sample per entity. Two observations within 0.1 yalm of each other mark it stationary, and the latest such spot becomes the sample. An entity never seen standing still keeps its latest position. A walker that stood still and then left keeps the spot where it stood.
- `map_id` comes from `windower.ffxi.get_map_data(index)`. `model` and `look` come from the 0x00E packet (`look` is the 4 bytes at 0x30, `model` the short at 0x32, per Windower's `packets/fields.lua`). They are kept by entity id until the entity is recorded, because the slot of a freshly spawned entity is often not filled in on the frame after its packet. Before the first packet for an entity, `model` falls back to `mob.models[1]`.

### Load on the game

- Per 0x00E packet: a few byte reads into a table keyed by entity id. The mob slot is read on the next frame, after the client has applied the update, and again by the sweep.
- Per frame: the pending packet indices, plus 32 indices of a sweep over all 0x900 mob slots (one full sweep every 72 frames, about 1.2 s at 60 fps). The sweep catches entities loaded before the addon and confirms stationary ones.
- Writes happen only for zones with changes: every 60 s, on zone change, on logout, on `flush` and on unload. Each write goes to `<zone>.json.tmp` and is then renamed, so a crash never leaves half a file.

On entering a zone the addon reads that zone's existing file back, so captures add up across sessions and a reloaded entity seen at the same spot is confirmed stationary.

## File format

`remapster-capture/1`, one entity per line, sorted by index:

```json
{
 "format": "remapster-capture/1",
 "client_version": "30261102_1",
 "captured_by": "remapster_capture 1.0.0",
 "zone": 246,
 "entities": [
  {"zone": 246, "id": 17784889, "index": 57, "name": "Home Point #1", "x": 37.188, "y": 8.75, "z": 0, "map_id": 0, "model": 51, "spawn_type": 2, "captured_at": "2026-12-14T21:49:07Z", "first_seen": "2026-12-14T21:49:07Z", "last_seen": "2026-12-14T21:49:07Z", "stationary": true, "samples": 4, "status": 0, "look": "00003300"}
 ]
}
```

Every field the gatherer requires is always present. Beyond that, the addon writes these optional fields, which the gatherer's reader ignores:

| field | meaning |
|---|---|
| top-level `zone` | the zone of every entity in the file |
| `first_seen`, `last_seen` | ISO 8601 UTC, first and latest observation |
| `stationary` | the sample was seen twice at the same spot |
| `samples` | observations so far |
| `status` | the mob's status at the latest observation |
| `look` | hex of the 0x00E look bytes (0x30-0x33), `null` until a packet arrives |

`map_id` and `model` are `null` when the client gave no value. The gatherer's reader accepts that (it checks that each key exists, and treats a null `map_id` as unknown floor).

`client_version` is the newest patch id in `FINAL FANTASY XI/patch.cfg` (its first block lists every patch), or the `client_version` setting when set, or `unknown`.

## Feeding the gatherers

Point the gatherer at the capture folder, or copy the files into `addons/remapster/metadata/captures/`, which it reads by default:

```sh
python3 -m tools.gatherers --gatherers travel --captures addons/remapster_capture/data/captures
cp addons/remapster_capture/data/captures/*.json addons/remapster/metadata/captures/
```

`data/` is gitignored. Commit captures by copying them to `addons/remapster/metadata/captures/`.

## Wanted list

`wanted.lua` lists, per zone, every entity the `travel` gatherer would place (home points, survival guides, waypoints, Unity junctions, Eschan portals, confluxes, geomagnetic founts): icon key, id, index and name. `missing`, the counter and `filter travel` use it. Regenerate it from the repo root after the rules or the client change:

```sh
python3 -m tools.capture_wanted        # writes addons/remapster_capture/wanted.lua
```

It needs `tools/gatherers` in the tree. The shipped list came from client tables dated 2026-11-27: 831 entities in 165 zones.

The DAT lists all five Home Point slots in 67 zones whether they exist or not, so some wanted entries never spawn. `missing` cannot tell an unspawned slot from one you have not walked past yet.

## Tests

```sh
cd addons/remapster_capture && lua5.1 tests/test_capture.lua    # or luajit
```

The test stubs `windower`, `config` and `texts`, feeds the addon a Port Jeuno mob array and a 0x00E packet, and checks the written files. With `RCAP_KEEP=<dir>` the end-to-end test leaves its `data/captures/246.json` in `<dir>`, which the gatherer can then read:

```sh
RCAP_KEEP=/tmp/rcap lua5.1 tests/test_capture.lua
python3 -m tools.gatherers --zones 246 --gatherers travel --captures /tmp/rcap/data/captures --out /tmp/rcap/out
```

Both home points then land on the hand-placed markers (2 matched, 0 px).

## In-game checklist

The parts below can only be checked in game. Report anything that differs.

1. `//lua load remapster_capture` prints no error. In a town the counter appears top left after a second, with no character cut off.
2. Port Jeuno: `//rcap status` shows a growing entity count and `wanted N/5`. `//rcap missing` lists the home points you have not walked near.
3. Walk to Home Point #1. The wanted count goes up. `//rcap flush`, then open `data/captures/246.json`. The Home Point #1 line has `"model": 51`, a non-null `look`, `"spawn_type": 2`, `"map_id": 0`, `"stationary": true`, and a `client_version` like `30261102_1`.
4. Target Home Point #1 and run `//rmp t`. Remapster prints its map pixel position. Keep it for step 12.
5. Zone into another area. The chat stays quiet, and the old zone's file exists and is complete JSON.
6. In a multi-floor zone (e.g. Ru'Lude Gardens or Batallia Downs), check that `map_id` differs between floors.
7. `//rcap status` lists skipped spawn types and `//rcap skipped` names them. Note any not described under "What it records", especially if a travel NPC is missing from the file.
8. `//rcap mobs` on in a field zone: monsters appear in the file. Toggle off again.
9. `//rcap filter travel` in a town: the count stops growing except near travel NPCs. `//rcap filter all` to restore.
10. Watch for stutter while running through a crowded town with the addon loaded and unloaded. There should be no difference.
11. `//lua unload remapster_capture`: the file is saved and no `.json.tmp` is left behind.
12. Run the gatherer on the captures (see above). In `markers/246.json`, Home Point #1 lands within a few px of the step 4 position, and `report.md` shows the home points as matched.
