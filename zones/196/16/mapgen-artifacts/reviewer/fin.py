import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the mine as the data and the game map have it: every tunnel, chamber, pond and dead end is there, all ways are open and the walls join. Only one blemish at the three south passages is left."
d['coverage']['G-10']="west passage south is open through its narrow door and fades out; a sliver of floor shows outside its walls, see the finding"
d['coverage']['H-10']="middle and east passages south are open through their doors and fade out; the same sliver of floor as in G-10"
d['new']=[{"role":"compose","cell":"G-10/d2","box":[945,1258,1038,1272],"ids":["floor-2","floor-3","floor-4"],"severity":"low","category":"correctness","title":"Slivers of passage floor show outside the walls","text":"Just south of the three doors (y about 1259 to 1268) the floor past the passage widens at once to its full width, while the walls compose draws along it bow out slowly. So a sliver of floor up to about 1 px wide, with a straight edge and a corner, shows on the land side of the wall. It is seen only when zoomed in. Right would be: the floor's edge runs under the wall line all the way (W-01). Also in: H-10."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 196/16 (Gusgen Mines)

All 17 cells were looked at beside the heights, the texture and the game map. One low finding, for compose: slivers of floor outside the walls at the three south passages.

Unsure of:

- The hole in the west end chamber (F-8) is not on the game map. The 3D view of the zone shows floor at its foot, so it is drawn rightly as a hole. Which map it lands on was not checked.
- The mining markers at (743, 1029) and (1225, 1205) lie a little outside the drawn floor. The data has no floor there, so the walls were not questioned.
- The rubble heap in the east pond chamber (I-7) is left out. The game map has none and floor goes on round it, so this was accepted.
- The floor runs from about 10 to 30 yalm, but the tone hardly shows it. That follows the set minimum range of the tone; an editor may want more.
""")
