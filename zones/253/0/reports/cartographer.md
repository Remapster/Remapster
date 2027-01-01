# Cartographer, map 253/0, regeneration run of 2026-12-31 (second ticket), round r0

One change in the drawing: the tunnel's mouth in K-9.

- **ticket-2026-12-31, F006 (fixed):** wall-4 now ends at (1466, 1133) and wall-5 at (1466, 1140), 7 px apart instead of 5. The point before each end moved 1 px with it, and so did the floor's edge. On the preview the mouth reads as open; compose now tapers the two line ends there, as it does at most other tunnel mouths. It is a little wider than the true floor there, and 2 px wider than on the original (5/0), on purpose.
- **ticket-2026-12-31, F007:** the small mountain stencil in H-9 is the decorator's. No wall or floor changes for it.
- **small-hollows-out:** still done. None of the eight hollows has a line or a hole in the floor.

Nothing else was changed. The original keeps its narrower mouth, unless somebody changes it there too. The points under "Still unsure" and "Unsure" below still stand.

# Cartographer, map 253/0, regeneration run of 2026-12-31, round r0

One change in the drawing: the end of a tunnel in F-9.

- **small-hollows-out:** nothing was left to do. The eight hollows (wall-25 to wall-32) had gone with the change of the original. I checked each of the eight places: no line is left there, the floor covers it, and no floor piece has a hole. The preview shows no fill there either.
- **floor-6, which the brief lists as not carried over (G-10):** its holes for the hollows are gone here too. The way out in F-12 stays closed, as this zone has none.
- **Row 8 of the brief's table (F-9), changed:** the ridge tunnel from the south ran on to the tunnel at y 1172, as on the original. Here it ends closed at (816, 1193): there is no floor between the two, and in 3D rock stands there. The last run had missed it. I shortened wall-93 and wall-94 and drew the end.
- **Rows 7 and 16 to 20:** I looked at these against the texture maps. The drawing fits, and nothing changed.
- I compared the whole preview with the game map and found nothing else to change.

Still unsure: door _712 is in the data at (812, 1192), beside the new tunnel end, but its foot is at 114 yalm and the tunnel floor at about 34, so I drew no opening for it. `svgq doors` calls it narrow. Also the points under "Unsure" below. (The tunnel mouth in K-9, named here before, is settled by F006 above.)

# Run of 2026-12-28

## Round r0

The drawing is that of the original (5/0). I changed only what differs here. There were no remarks and no findings.

### Changed, by row of the table in that run's brief (the numbers are others now)

- **1, 9 (I-5, H-6):** took out the tunnels under the field and closed their six holes. The tunnel J-5 to K-6 stays, with its loop cut down to a short closed arm.
- **2, 13 (K-7):** took out the tunnels, three holes, and the side way at L-8. High land lies over that side way now. The wall closes at the field's south-east corner.
- **3, 12 (J-9 to J-11):** took out the tunnels, two holes and the way out.
- **4, 10, 11 (H-8, I-7):** took out the way behind the frozen waterfall, the way south of the field, all tunnels of the pinnacle and their ways out. The field is closed all round.
- **5, 8 (G-9):** took out the way out and the tunnel from it to the ridge's upper storey.
- **6, 7 (F-12):** took out the way south-west and its exit. The field ends at its cliff.

I checked each closing against the height map, and those at H-8, K-7 and F-12 in 3D too. The heights are even where the holes were.

### Left as it was

- The tunnels F/G-6 to H-6, L-8 to K-9 and H-11 to I-11, and the other tunnels of Thousandfall Ridge.
- The small cavern with a pool at the end of the lowest ridge tunnel. The table does not list it as different.

### Unsure

- Whether the doors of Thousandfall Ridge (_711 to _717) open here. If not, the high fields may have no way up. I kept them, as the game map draws them, and kept the ridge tunnels pale as on the original.
- Door _718 is in the data at the frozen waterfall, but the rock behind the ice looks closed. I drew no opening.
- The height tone has hard edges on top of the ridge. They come from how the data splits it into levels. I tried another level for the two floor pieces, which was worse, and put it back.

## Round r1

- **F001, fixed:** the gully of the south-east field now ends in J-10 with a rounded foot, as on the game map. The part that ran on into J-11 stood on flat ground and is gone. I had missed it in r0, so I checked all other ledges against the heights: each stands on a drop.
