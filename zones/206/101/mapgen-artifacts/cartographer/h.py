import json
D,R,E=["decorator","reviewer"],["reviewer"],["editor","reviewer"]
def e(id,f,t,b,**k): return dict(id=id,**{"for":f},text=t,applies_to={"box":b},**k)
all_=[448,400,1600,1480]
json.dump([
e("two-parts",D+["editor"],"The map is two parts, one over the other. floor-L1 is the stands with the ring at their top, where people arrive from Fei'Yin. floor-L0 is the arena with its corridor and three chambers, some 28 yalms below the ring. No way on foot joins them: a parapet stands between the lowest seats and the arena, so the way over is probably a transport. That the arena is an island in svgq reach is right.",[919,413,1257,1175],meant=True),
e("stands-full-lines",E,"The stands have full lines, as the exit is on them (F-03). But the data has an unseen wall between the exit's mouth and the seats, so perhaps nobody gets to the seats. Question for the editor: full lines or pale ones for the seats?",[633,549,1543,1459]),
e("unseen-wall-sw",D+["editor"],"An unseen wall stops people both ways in front of the corridor from Fei'Yin. It runs along the inner edge of the ring and turns to the outer wall at its west end. So the ring's edge has no gap for the stair here, unlike in the other five parts, and a short line crosses the ring at 820,1340. The part of the stands behind it is an island on purpose. East of 917,1366 the data shows no such wall, and I carried the edge on to the pier.",[765,1112,1062,1401],meant=True),
e("seat-rows",["decorator","reviewer"],"The stands are rows of seats, each about 1 yalm high and 9 px deep. I drew lines at three edges only: the ring's inner edge and both sides of the walk half way up (height 14.4). A line at every row would be near black. Thin lines for the rows, as for stairs, would help. Cracked and sunken blocks in the rows are left out.",[686,602,1490,1406]),
e("stand-stairs",["decorator"],"A stair about 14 px wide, steps of half a yalm, climbs the middle of each of the six parts of the stands, from the lowest walk to the ring, in line with the short corridor there (east, west and the four slants). The gaps in the edge lines are these stairs. I left plain floor.",[686,602,1490,1406]),
e("corridor-steps",["decorator"],"The corridor north of the arena goes down to the chambers by low steps, seen in 3D between about y 670 and 770. Plain floor here.",[1075,670,1101,770]),
e("piers",D,"Six solid piers cross the stands and nobody gets onto them: closed outline, bare paper inside (F-05). The ring runs through each by a narrow passage, 13 px wide, open at both ends. The block outside that passage is solid too. The white gaps in the texture map are the backs of the piers, no pits.",[633,549,1543,1459]),
e("gates",D,"Five of the six gates round the arena are shut by a door with no floor behind: a wall line (E-01). Only the north gate is open. The two loose ends that lint names at 1075,875 and 1101,875 are its two sides, where the dashed corridor begins.",[960,866,1216,1144]),
e("under-stands",D,"The corridor and most of the side chambers lie under the stands, so they are dashed there (F-07). The north chamber, and the tops of the side chambers, lie outside the stands and are solid. The small islands svgq reach names there are parts of these chambers cut by the outer wall above.",[889,413,1287,664],meant=True),
e("blind-corridors",D,"Five short corridors leave the ring and end at a wall. They are no exits.",[582,558,1594,1450]),
e("tone",R,"mg tone has a least scale of 120 yalm, so the stands and the arena get nearly the same tone. I left its heights as they are.",[633,549,1543,1459]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: Qu'Bia Arena (206/101), r0

No remarks and no findings were open. There is no game map, so shapes come from the texture map, height maps and 3D pictures.

## What I drew
- Arena: the fighting floor, its rim, five shut gates and the open north gate.
- Corridor and chambers: solid outside the stands, dashed under them.
- Stands: the outer wall, the ring, six piers with the passages through them, five short blind corridors, and the corridor to Fei'Yin.

## On purpose
- The stands repeat six times, so I drew one part on whole px and turned it. Lines are up to a few px off the traced ones.
- The parapet round the arena is one line, its inner side; the two traced lines are 7 px apart.
- Seats are about 1 yalm high. Only three edges have a line, with gaps at the stairs. The rows are left to the decorator.
- Broken blocks in the seats, small ribs in the corridors and the jogs at the gates are left out.
- The corridor to Fei'Yin is cut at the zone line, with a short fading piece behind it. The long winding way in the data beyond it is left out.
- An unseen wall in front of that corridor is drawn as the edge of the ring, without a gap, and a short line across the ring.

## Unsure
- Whether people can get to the seats at all: the unseen wall says no, the exit speaks for full lines. I drew full lines. An editor should decide.
- Whether the ring is open east of the unseen wall. The data shows nothing there, so I left it open.
- How people get from the stands to the arena. I found no way on foot.
""")
