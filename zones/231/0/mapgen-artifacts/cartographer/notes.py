import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
h=[e for e in h if e['id']!='residential-bridge-drawn']
h.append({"applies_to":{"box":[1470,1172,1546,1246]},"for":["decorator","reviewer"],"id":"residential-bridge-drawn",
"text":"Remark residential-bridge: the way to the Residential Area narrows on purpose to a bridge 18 px wide, from 1492,1210 and 1504,1198 to 1505,1223 and 1517,1211. The notch on each side of it is where the ground drops 8 yalms to black water. The remark wants no new water, so both notches stay bare and the moat still ends at its line, at 1510,1187. Laid floor goes on to the line 1502,1234 to 1530,1206, where natural ground begins."})
open(p,'w',encoding='utf-8').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
p='out/report.md'; s=open(p,encoding='utf-8').read()
new='''# Report: map 231/0, Northern San d'Oria, run of 2026-12-31, r0

## This round
- residential-bridge: drawn. The paved way ends at 1485,1217 to 1513,1189, and a bridge 18 px wide goes on south-east between two solid built lines. Behind it the way has its old width again. Laid floor runs to the line 1502,1234 to 1530,1206, and natural ground and natural walls begin there.
- Some points are 1 px off the remark's, so that all lines run at 45 degrees and join the old walls.
- The short ends of the way before and behind the bridge have built lines too, as the ground drops 8 yalms there.
- The moat's outline is unchanged and there is no new water. I touched no labels. Only two floors and four walls of Residential Way changed.
- Not sure: the game map draws the crossing as a square about as wide as the way, with no narrow part. The drawing follows the remark and the height map instead.
- Checks: I looked at the preview of the bridge, its surroundings and the whole map. svgq reach still reaches all six exits, the residential one too. lint names eight loose ends, none at the bridge. reach, doors and drops also still report spots, none of them at the bridge; the doors and islands are those explained below and in the handoff.

# Report of the run of 2026-12-23

'''
s=s.replace("# Report: map 231/0, Northern San d'Oria, r1\n\n",new,1)
assert new in s
open(p,'w',encoding='utf-8').write(s)
