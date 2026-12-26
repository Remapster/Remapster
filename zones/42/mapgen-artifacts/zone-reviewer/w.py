import json
d={"format":"remapster-review-delta/1",
"summary":"The three maps fit together: the shaft stairs between 42/1 and 42/2 and the west ramp between 42/2 and 42/3 lie at the same place on both sides and have open mouths. Walls, floor, heights and back rooms look like one hand. One thing differs: the west way of 42/1 fades out as if it led on, while the dead ends of 42/2 and 42/3 are closed.",
"new":[{"map":"42/1","role":"cartographer","cell":"G-9","box":[876,1094,948,1172],
"ids":["floor-4","wall-t4663d","wall-1"],"severity":"medium","category":"wrong",
"title":"The west way is open, though it leads nowhere",
"text":"The way south-west of the ring fades out with dashed sides (floor-4 on context), so it looks like an exit or a passage. exits.json has no exit here, passages.json has no passage here, and in 3D the way ends in the dark. On 42/2 the four ends of the north caves, and on 42/3 the ends of the north and south tunnels, are the same kind of dark end and are closed with a wall. E-01: on an alternate, a way whose exit is gone is closed. Right: floor-4 is plain floor-L0 floor like floor-3, wall-t4663d goes on from (912,1117) and wall-1 from (930,1137) as solid walls along its sides, and they meet round its end at about (882,1146), (888,1160), (898,1166). People can walk there, so the way itself stays."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 42

One finding, on 42/1: its west way fades out as if it led on. The dead ends of 42/2 and 42/3 are closed.

## Unsure of

- **The foot of the shaft stairs on 42/1**, about (1065,1074): a solid line lies across the mouth. I did not raise it. The ring runs over the stairs there, about 14 yalms higher, so the line is the ring's ledge, and the dashed sides show the way going on under it (F-07). The low ways on 42/1 and 42/2 are drawn the same way. A player could still read it as closed.
- **The channel west of the walkway on 42/2**, about (718,1152) to (762,1152): it fades out open. I did not raise it. The game map draws it so, and it looks like the channel going on. The data has walkable floor in it from about x 745, but I did not find out whether people can get there. If they can, E-01 may ask for a closed end there too.
- **The west way on 42/1**: that it leads nowhere comes from the exit and passage lists and the 3D view. I did not see it in the game.
- passages.json also lists places where 42/1 and 42/2 only lie on top of each other, such as at the altar. I took the stairs and the ramp as the real passages.
""")
