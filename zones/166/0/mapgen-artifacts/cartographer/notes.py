import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='north-way-covered':
        e['applies_to']={'box':[582,530,622,628]}
        e['text']="The tunnel north of the north-west chamber is a covered way (E-08) on purpose, open at both ends (way-to-the-round-chamber). A rock face hides its mouth at about (594,620), but people walk through it: no wall and no ledge there. The game map does not draw the tunnel. It runs to the door _4m6 at (608,534) and no longer fades out. The door opens from both sides: a plain opening, no red bar and no arrow. This replaces what this handoff said before about a chamber on no map."
    if e['id']=='north-west-hole':
        e['text']="The closed line in the corner of the north-west chamber (D-5, wall-2) is the edge of a pond (W-12, hollows-with-water). It has no mark and no floor inside. Decorator: fill it with the pond colour, rm-f-pond (S-03), up to the line; the line is there already. Until then it shows bare paper. This takes back what this handoff said before about a dry pit: the floor data has deep water at the bottom, and it was seen in the game. The 3D view and the game map do not show it."
h.append({"id":"round-chamber","for":["decorator","reviewer"],"applies_to":{"box":[578,450,638,536]},
"text":"The anteroom and the round chamber (E-4) are laid floor with built walls, not a room in interiors, as way-to-the-round-chamber asks. The chamber's wall is one smooth round line of radius 28 px round (608,480), open only to the south; the pillars and the niches between them are left out on purpose. The floor runs on under the machine in the middle, which is no wall. Decorator: draw the machine there, about x 599 to 617 and y 470 to 486, its front to the south, with floor free all round it. The game map shows none of this."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')

p='out/report.md'; s=open(p).read()
a=s.index('## This round'); b=s.index('## Drawn')
s=s[:a]+'''## This round
- **way-to-the-round-chamber**: done. The covered way now runs from its mouth in the north-west chamber to the door _4m6 at (608,534) and no longer fades out. The door is a plain opening, 10 px wide on whole px (the door is 9.3 px). Behind it are the anteroom and the round chamber, as laid floor with built walls. The chamber's wall is one round line of radius 28 px, open only to the south. The machine is left to the decorator.
- **hollows-with-water**: done. The hollow at D-5 (wall-2) has lost its pit mark, and its line is unchanged. The handoff asks the decorator for the pond colour and takes back the dry pit.
- Nothing else in the drawing changed. There are no open findings.

'''+s[b:]
def r(x,y):
    global s
    assert s.count(x)==1,x; s=s.replace(x,y)
r('- The hollow in the north-west chamber as a pit.','- The hollow in the north-west chamber as the edge of a pond, without floor.\n- The anteroom and the round chamber at E-4 as laid floor with built walls.')
r('but the walkable floor runs through it.','but people walk through it. The game map leaves out the chamber at its end too.')
r('They get no line.','They get no line. Two more are the machine in the round chamber.\n- The pillars and niches of the round chamber are left out: its wall is one smooth line, as the remark asks.')
r('names five doors without a line: four are tiny objects in the middle of the east hall, and _4m6 lies past the edge of the map.','names four doors without a line: they are tiny objects in the middle of the east hall.')
i=s.index('- Whether the north tunnel can'); j=s.index('- The ledge at (671,1315): the height')
s=s[:i]+s[j:]
r('They are drawn as plain floor.','''They are drawn as plain floor. The brief now also lists four spots of 2 to 3 square yalms at their edges, 0.6 yalm deep, as hollows with water: (729,787), (814,1114), (1262,1305) and (679,813). I left them as they were, because the remarks name only the hollow at D-5 and ask for no other change. An editor may want to decide on them.''')
open(p,'w').write(s)
