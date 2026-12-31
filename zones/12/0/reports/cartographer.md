# Newton Movalpolos, map 12/0

## Regeneration of 2026-12-31, round r1

- **F007:** a wall line now crosses the tunnel south of the south hall at the barricade, (825,1401) to (838,1405) (`wall-144`). The tunnel behind it stays, closed at x 800 as tunnel-end-f11 asks, with paler lines, since nobody gets there (`wall-145`).
- **F008:** the wall between the two decks runs on to (953,1132) (`wall-146`). The way past it stays open.

`lint` now also names the free end at (953,1132), which is meant.

## Regeneration of 2026-12-31, round r0

- **tunnel-end-f11:** done. A wall line now closes the tunnel south of the round hall at x 800, where its ground ends (`wall-7`, with the edge of `floor-14`). The handoff entry `dead-end-south` says so.
- **The ticket (E-02):** nothing to draw. The preview shows solid sides that fade out at all eight exits, and none of their floors has a `data-covered` mark.
- **Exit z0c2:** a hairline seam across the way at y 1022 is gone. The floor past the exit (`floor-47`) now starts on the same two points as the map's floor.

The rest of the drawing is unchanged. The checks report what they did before: four open cavern lines, four tiny floor pieces, the hall gates without a line, and seven short drops of up to 2 yalms at the stairs and the hall at (1553,1160).

## Round r1

- **F001:** a line now marks the 4 yalm drop across the north walk at y 959 (`ledge-7`).
- **F004:** the two small jogs at (765,743) and (1390,1114) are gone.
- **F005:** the walkway and the lower platforms at (512,1382) and (1216,1114) share one line, open at the ramps.
- **F006:** the south arm of the cross hall is straight.

Nothing else in the drawing changed. With the new line the floor falls into three parts, which the handoff now explains.

## Round r0

First drawing. There were no remarks and no findings.

### What was done

- **Floor and walls.** The rock tunnels follow the walkable floor, smoothed, as natural ground with uneven walls. The plank walkways, decks and halls are redrawn with straight lines as laid floor.
- **Traced lines.** None of the 153 is kept under its own id. Many ran along scaffolds and the plates at the bottom of the pit. The walls follow the walkable floor instead, so all of them have new ids, and `svgq diff --traced` lists every traced line as dropped.
- **Ledges.** Inside the floor there are lines at the drops at (1248,864), (1216,959, since r1), (1216,1153), (912,1135) and (883,1046), and between the walkway and its lower platforms at (512,1383), (768,1242) and (1216,1113). The stairs to those platforms are left open.
- **Way to Mine Shaft #2716.** The plank way to exit z0ce is drawn from the picture, as the surveyor asked.
- **Caverns.** Their outlines come from the game map, as pale lines.
- **Halls.** The gates of the round halls are street, as on the game map, so there are no rooms.

### Left out on purpose

- Scaffolds, the plates at the bottom of the pit, and the upper deck over (1556,1156), which the game map does not draw.
- The pillars beside the walkways and the feet of the machines: landmarks, handed to the decorator.

### Reports that stay

- `reach` names exits as cut off (after r1: z0c0, z0c2, z0c4, z0cc and z0ce). The floor is three parts joined only by drops that work one way, and the walkable floor is split there too. The handoff marks this as meant.
- `doors` finds no line at 18 of 24 doors: the gates and machines of the halls, which are open floor.
- `lint` names four cavern lines that end open in the north, as on the game map.
- `drops` lists the edges of the machines, the hall gates, stairs, and the tunnels past the exits.

### Unsure

- Whether the cavern outlines should be this pale, and whether the caverns should be filled as pits. The game map does not fill them.
- That people can really drop down at (1248,864). It follows from the heights only.
- The tunnel end at (800,1438): it was left open then; closed since 2026-12-31.
