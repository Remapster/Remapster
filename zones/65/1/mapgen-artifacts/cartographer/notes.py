import json
p='out/handoff.json'; h=json.load(open(p))
n=[]
for e in h:
    if e['id']=='passages-g6':
        n.append({"applies_to":{"box":[828,716,964,756]},"for":["decorator","reviewer"],"id":"g6-closed",
        "text":"Both short tunnels of the chamber behind door _1t1 end at a wall now, at x 864 and x 928; floor-32 and floor-33 are out. The editors' remark g6-tunnels-end asks for it: tried in the game, nothing happens at either end. No name, no arrow and no sign belongs here, though the brief's table of exits has a line to 65/2 at (902, 745). The change on master to these two floors goes with them."})
        n.append({"for":["decorator","reviewer"],"id":"low-banks",
        "text":"The short curved lines in the open at F-8, H-8, I-9, J-9 and J-10 (ledge-165 to ledge-174, and the west end of ledge-65) are the low banks round the feet of the terrace corners, 1.5 to 2.2 yalm high, from the remark low-banks-go-on. The gap of 7 to 10 px in each is the smooth spot where people walk up, and is meant. They take no red arrow."})
    else: n.append(e)
json.dump(n,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; t=open(p).read()
t=t.replace("## This round\n","""## This round
- g6-tunnels-end, done: both tunnels of the chamber at G-6 end at a natural wall, at x 864 and x 928. The wall round chamber and tunnels is unbroken but for the door. floor-32 and floor-33 are out, and the handoff passages-g6 with them. Master had changed these two floors (data-covered="no") since the last run; the remark asks for them to go, so that change goes too.
- low-banks-go-on, done: ten new ledges (ledge-165 to ledge-174), and ledge-65 goes on round its corner. I set the points on the sharp edge in the height map, mostly within 1 to 2 px of the remark's. Each bank keeps its one opening, 7 to 10 px wide. The high cliffs beside them are as they were.
- no-tunnel-ledges: still so. Neither ledge has come back.
- floor-4 stays as master has it. Nothing else in the drawing changed.

## The run of 2026-12-30
""",1)
t=t.replace("- The two tunnels at G-6: which map each leads to. The brief does not list them.\n","- G-6: the brief's table of exits has a line to 65/2 at (902, 745), set by hand, \"Mahogany Door\". The remark wants no name there, so I told the decorator to draw none. The editors may want to look at that line of the table.\n- The new banks are short, so compose thins most of them at both ends.\n")
t=t.replace("## The last run, r2","## The run of 2026-12-27, r2").replace("## The last run, r1","## The run of 2026-12-27, r1")
t=t.replace("- F008, fixed: floor-32 and floor-33 have","- F008, fixed (since overtaken by g6-tunnels-end): floor-32 and floor-33 had").replace("their sides are dashed now, as","their sides were dashed, as")
t=t.replace("- Five exits and six passages, open, with a short way beyond.","- Five exits and the passages to 65/3, open, with a short way beyond.")
open(p,'w').write(t)
