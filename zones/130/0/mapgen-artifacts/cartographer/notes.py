import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
e=next(x for x in h if x['id']=='basins')
e['text']=("All 60 basins are ponds, not pits (remark hollows-with-water, W-12): the floor data has deep water at the bottom of each. "
"Decorator: fill each one with the pond colour, rm-f-pond (S-03), right up to its line, in the shape of these closed lines: "
"wall-8 to wall-13, wall-32 to wall-37, wall-80 to wall-85, wall-104 to wall-109, wall-152 to wall-157, wall-176 to wall-181, wall-227 to wall-232, wall-251 to wall-256, "
"wall-348, wall-349, wall-362, wall-363, wall-390 to wall-393, wall-414 to wall-417. "
"Until then they show the bare paper colour; no floor lies in them. The lines are the edges and stay as they are; the footbridges between the basins are floor and stay clear of the water. "
"This takes back what this entry said before (pits, add no water) and goes before the surveyor's black-pits, which says the game map shows no water there.")
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p,encoding='utf-8').read()
a=s.index('# Ru'); b=s.index('## How it is drawn')
s=s[:a]+"""# Ru'Aun Gardens, round r0

Run for a regeneration ticket: the cartographer's feedback changed on master. The drawing goes on from the last run. There were no findings.

## This round
- Remark hollows-with-water, done: the mark `data-pit` is off all 60 closed lines it names, so compose no longer fills them brown. No line moved, and no wall, bridge or platform changed. The basins now show the bare paper colour until the decorator fills them.
- The handoff entry `basins` now tells the decorator to fill each with `rm-f-pond` (S-03). It takes back what it said about pits, and says that it goes before the surveyor's entry `black-pits`.
- The rest of this report is from the earlier runs (2026-12-27 and 2026-12-30) and still holds.

"""+s[b:]
def r(x,y):
    global s
    assert s.count(x)==1,x; s=s.replace(x,y)
r("- The basins are pits. The data calls them water; the game map shows filled shapes.","- The basins are ponds, by the remark hollows-with-water. The game map shows filled shapes there, not water.")
r("- Whether the basins should be water.\n","")
r("## Checks\n","""## Checks
- Basins, this round: all 60 lines are closed, and every spot in the brief's table "Hollows with water" lies in one of them. No floor lies in them but for slivers under 4 square px at the footbridges' edges, in 10 of them, which the wall line covers. I compared the preview before and after at all 60.
- `finish`, this round: `lint` lists 78 loose ends and `doors` 13 doors with no line; I did not go through them again, as no line moved. `drops` stopped with the error below.
""")
r("In the last run I ran it","In the first run I ran it")
r("(`gen.py` of the last run,","(`gen.py` of the first run,")
open(p,'w',encoding='utf-8').write(s)
