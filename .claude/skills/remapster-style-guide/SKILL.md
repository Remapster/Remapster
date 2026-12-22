---
name: remapster-style-guide
description: The style guide of the Remapster maps - how walls, floor, rooms, exits, water, landmarks, labels and shading look on a City, World, Dungeon or Battlefield map. Use when you draw, review or change a map, when you need to know whether something on a map looks right, or when an editor makes or changes a rule about how maps look.
---

# Style guide

How a finished map looks. How a role works, its tools and its files are in the role's own skill.

## What to read

Read `common.md`, then the file of the map's type. That file holds only what differs from the common guide or adds to it; where the two differ, the type's file counts.

| type | what it is | read |
|---|---|---|
| City | towns; also ships and airships, if one is ever drawn | `common.md`, `city.md` |
| World | open areas under the sky; also Abyssea, Escha and Reisenjima | `common.md`, `world.md` |
| Dungeon | closed areas: caves, towers, ruins; also beastmen forts in the open | `common.md`, `dungeon.md` |
| Battlefield | active content: a single arena, or an event such as Dynamis, Odyssey, Assault or a [U] zone | `common.md`, `battlefield.md`, and the file it names there |

## How a map's type is known

`zones/<zone>/zone.json` gives the zone's `type`: `city`, `world`, `dungeon` or `battlefield`. A map with a `type` of its own, such as an arena in a dungeon, goes by that one. A battlefield also has a `look`: the type whose look it takes.

An editor can change both. Where the type is missing, mapgen takes `dungeon` and says so; the map is drawn all the same.

## Which rule goes first

1. A remark on this map.
2. The style guide.
3. The role's skill.

A remark holds for its own map. It becomes a rule here only when an editor says so.

## Who changes the guide

The editors, Akaden and Spalose, decide the rules. A rule one of them decided has the name and date behind it. A rule without a name is how the maps are drawn until an editor says otherwise; it counts the same.

Each rule stands in one place: in `common.md` if it holds everywhere, else in the file of its type. Colours, widths and sizes are in `docs/style/tokens.json`; the guide names the class, and gives a number only where a role needs it.
