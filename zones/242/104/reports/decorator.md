# Heavens Tower, 242/104: decorator, r1

## This round

- F004: the balcony has no fill any more, and neither has the telescope's stand, which is floor too.
- F005: the feathered statue moved 8 px east and is about a sixth smaller, clear of the edges of its arm.
- The star moved 8 px west: its lower right foot touched the edge of its arm in the same way.
- The cartographer split the southern landing and the curved flight from the walkway. The stairs there still fit and are unchanged.

There are no remarks. The map has no game map, so shapes come from the texture maps, the height maps and 3D views.

## Drawn

- Stairs: the flights on the north walkway, on the south walkway and in the curve down to the Second Floor, and the flight in the chamber's stairwell.
- Landmarks: the star and the feathered statue on the side arms, the round well in the side room, and in the chamber the balcony with its twin stairs and the telescope on its stand.
- Decorations in the chamber: the step in the floor, the folding screen, two urns.
- Label: Elevator, on the south walkway, with a leader to the platform.
- There is no water on this map, no exit to another zone and no one-way drop that needs an arrow.

## Unsure

- The flight in the chamber's stairwell is in `decor.svg` but not in the finished map: compose leaves out stairs that lie wholly inside a room. The well looks like a plain opening. The reviewer has raised it for compose (F003).
- The step in the chamber (about 1.2 yalm) is a thin line of mine. It may have to be a ledge from the cartographer.
- A cloth hangs across the foot of both balcony stairs. The data says people get up; I could not confirm it.
- That the round platform is a lift comes from the brief. The data does not say so in words.
- The chamber has no name here, as no file gives one.

`decor-check` reports the east balcony stairs as outside the room. The room's outline is in two pieces, and the check closes each with a straight line; the stairs lie inside the real outline.
