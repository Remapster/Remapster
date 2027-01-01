import json
p='out/handoff.json'; h=json.load(open(p))
i=[e['id'] for e in h].index('no-water')
h[i]={"id":"basins-filled-as-ponds","for":["reviewer"],"applies_to":{"box":[760,848,1384,1320]},"text":"All 13 basins are filled with the pond colour, rm-f-pond (S-03), after the remark hollows-with-water (W-12). This takes back the older entry no-water, which called them dry pits: the 3D view does not show this water. Each fill has the shape of the cartographer's closed line, which is its edge, so no second, thin edge is drawn on it. The game map shows plain floor at all of them: a known difference. Of the smaller pond of each pair in the two wide halls, at (976, 936), (1056, 920) and (864, 984), only a speck of about 3 by 1 px shows between the lines."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
rep("- No water, landmarks or decorations: the game map has none,","- No landmarks or decorations: the game map has none,")
a=t.index("- The data flags the basins"); b=t.index("\n",a)+1
t=t[:a]+"- Taken back on 2026-12-31: this report called the basins dry pits. They hold water, see the last section.\n"+t[b:]
t=t.rstrip()+"""

## Run of 2026-12-31, round r0
- The regeneration ticket's change (remark hollows-with-water): the cartographer made the 13 basins ponds instead of pits. Each now has the pond colour (S-03), in the shape of the cartographer's line, which stays as its edge. The older statements that they are dry are taken back here and in the handoff.
- Stairs, the red arrow, the exit label and its arrow are unchanged. All 13 ponds were looked at in the preview, and the whole map beside the game map; the checks are clean.
- Unsure: the smaller pond of each pair in the two wide halls is nearly all line, so only a speck of colour shows. A bigger one would need another line from the cartographer, and the remark asks for its present size.
- Not coloured: the shallow gutters in the square rooms at (1056, 1056) and (1184, 1056). The data has water in them, but the floorplan leaves them out, and the remark does not name them. The cartographer has put this question to the editor (gutters-left-out).
"""
open(p,'w').write(t)
