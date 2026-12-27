# Report, cartographer, r0, map 34/15

First drawing. There were no remarks and no findings.

## What I did
- The palace is built from a few repeated pieces: hall, octagonal cell, bay, alcove, square room with a well, hexagon room, corridor. I measured each piece on the walkable floor and set it on every place where the data has it. Equal places therefore look equal. The script is `scratch/build.py`; the lines have new ids, not those of the traced ones.
- All walls are built and straight, all floor is laid and on `floor-L0`.
- Each of the 33 doors is an opening 10 px wide or a little more (the door is 9.2 px).
- The five wells are pits (W-12).
- The two open ends fade over their last 32 px. I set `data-covered="no"`, because compose dashed them and the game map draws them solid.

## Different from the game map, on purpose
- One hexagon room per block, not two. I looked at all five spots in 3D with the whole zone: behind the sham door there is nothing.

## Left out on purpose
- Traced lines under the floor round the wells (2 to 8 yalms down), and broken strokes in the hexagon rooms.
- `svgq.py finish` still names 43 drops, up to 2.2 yalms. Those in the hexagon rooms are the two rails; most of the others are short edges beside the raised end of the alcoves. I read them as ornament and did not look at each one.
- Small swellings of the corridor walls and the stepped corners of the halls, drawn as straight lines and one slant (W-07).

## Unsure
- Hexagon rooms: in 3D the middle is an open ring over a shaft, but the walkable floor runs through it and the game map draws a plain room. I drew plain floor, as the surveyor asks.
- Western open end: no zone line is listed, so its faded 32 px may be floor people can walk on to the end.
- Side alcoves beside the wells: the walkable floor runs on into the well room, but 3D and the game map show a wall. I drew the wall.
