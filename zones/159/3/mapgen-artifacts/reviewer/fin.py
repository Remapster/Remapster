import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both remarks are followed: the pond reaches its outer wall, and the way past the exit to Yhoator Jungle ends at x 755 with its arrow and name. All doors and ways are open. One fault is left for the cartographer: the end of the cave to Den of Rancor has a wall line across most of the way."
d['remarks']={"cartographer:garden-pond-wall":"followed: the wall has all the points of the remark, the water lies right up to it, and the bank's walls, the shore and both ledges are where they were",
"cartographer:west-exit-way-shorter":"followed: the way ends at x 755 between y 928 and 954 and fades out, its sides are solid, nothing is left west of it, and arrow and name stand at its end"}
d['coverage']['J-9']="library hall, open at doors _mf4 and _mfa; the gaps lint names are the opening of _mfa, and the three 1.1 yalm drops are furniture, which has no line"
d['new']=[{"role":"cartographer","cell":"K-9/c4","box":[1386,1196,1432,1224],"ids":["floor-40"],"severity":"medium","category":"wrong",
"title":"A wall line runs across the end of the cave to Den of Rancor",
"text":"The last side of floor-40 goes from (1427,1207) west to (1392,1220), so its wall turns the corner in full ink and runs across most of the way, and only a gap of about 12 px is left, facing west. The cave looks shut to the south, and the exit's arrow starts behind that line (E-01, E-02). Texture, height map and walkable floor all show the cave going on south at full width there, from x 1390 to x 1426 at y 1216, where the data ends. Right: the east side goes on south from about (1427,1196) to (1426,1216), the west side ends at (1390,1216), and the open end is the whole south side between them, so that both sides fade out alongside each other and the arrow starts in the opening. Keep the rest of the cave as it is."}]
d['changes']=[{"id":"F001","status":"accepted","why":"E-09 lets a line fade where the arrow's light border crosses it; the ledge is dark on both sides of the arrow and reads as a ledge"},
{"id":"F002","status":"open","why":"the north ends of ledge-1 (1127,992) and ledge-2 (1177,992) are still cut square at full width; for compose, low"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of the run for the regeneration ticket, map 159/3

All 21 cells asked for are looked at. Both remarks of 2026-12-30 (garden-pond-wall, west-exit-way-shorter) are followed. One new finding, medium, for the cartographer: a wall line across the end of the cave to Den of Rancor (K-9). It is not part of the ticket, and the reviews of 2026-12-27 did not raise it. F001 is accepted, as E-09 allows the fading; F002 stays open, low, for compose.

## Routes

- Yhoator Jungle to the west hall and its inner chamber: F-7, G-7, G-8. Clear; the shorter way in reads as an exit.
- West hall to the round junction and its niche: G-8, G-9. Clear; a dead end, as on the game map.
- West hall by the north stairs to the north hall and its inner chamber: G-8, H-8, H-7, I-7. Clear.
- North hall to the garden: I-7, I-8. Clear; the pond reads as water round the walkway.
- North hall to the end chamber: I-7, J-7, J-6. Clear.
- West hall by the south stairs, past two chambers, to the library: H-8, H-9, I-9, J-9. Clear.
- Library by the north door, past four chambers, to the east hall: J-9, J-8, K-8, L-8. Clear.
- East hall to the north corridor, over the ledge: L-8, L-7, K-7, J-7. Clear; one way, east to west. `stops.geojson` also has a drop there with no way back.
- East hall by the stairs and the cave to Den of Rancor: L-8, L-9, K-9, K-10. Raised: the end of the cave looks shut to the south.

## Unsure of

- **One-way arrow at the broken edge (K-7)**: the data supports it; nobody has tried it in the game.
- **Door _mfa (J-9)**: it may be a hidden or one-way door. It is drawn as a plain opening, as R-07 asks.
- **East half**: the game map does not show it, so it could only be checked against the data.
- **Severity in K-9**: the name and the arrow still show that an exit is there. It is medium because the line itself is wrong and lies across the way.
""")
