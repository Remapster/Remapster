import json
old={e['id']:e for e in json.load(open('handoff.json' if 0 else 'out/handoff.json'))}
def h(i,f,b,t,**k): return {"id":i,"for":f,"applies_to":{"box":b},"text":t,**k}
R=["reviewer"]
H=[old['mamook-drop'],
h("aydeewa-signs",R,[190,560,1820,1480],"Wajaom Woodlands has ten tunnels to Aydeewa Subterrane, so mg sets a sign at each (E-12) in place of the six names. The decorator's preview still shows the names and no sign. The four leaders drawn by hand in decor.svg (z1f6, z1fe, z1fg, z1fi) and the leader of z1f4 are taken out, as E-12 wants none. In the preview those five tunnels therefore have only the name between them. If the finished map has no signs either, they need leaders again. The bushes keep about 26 px clear of the far end of each tunnel, for the signs."),
h("aydeewa-numbers",R,[190,560,1820,1480],"As long as the names of Aydeewa Subterrane show, each line with map numbers stands clear of walls, landmarks and other names. The names of z1f8, z1fa, z1fc, z1f0, z1f2 and z1f4 moved for that. svgq.py labels still reports some, because it measures the number line as wide as the name."),
h("z1f2-leader",R,[1130,1240,1295,1350],"The leader of z1f2 leaves the tunnel at a slant, as leader-beside-wall asks. It crosses more than the south wall and the coast, since the wood-edge walls now close the hollow on its east side too. Any slanted line crosses them. The sign takes its place."),
h("judenah-place",R,[1449,1179,1503,1299],"Judenah Signal Tower stands where the game map has it, about 70 px east of its place in the data, as judenah-signal-tower asks."),
h("tower-octagons",["cartographer","reviewer"],[773,580,795,602],"The watchtowers are stencils and hide most of the octagons wall-t65229, wall-329 and floor-33 under them. Parts of the two western octagons show as dark corners beside the arch. The octagons are not needed for the figures and can be taken out."),
h("hollow-g9-arrows",R,[820,1070,890,1185],"Two red arrows for hollow-g9-drops. The south one crosses the ledge at (830, 1177) in 0.45 of full size. The north-east one crosses at (870, 1087) in 0.36, about 10 px north-west of the spot in the remark: at (874, 1096) the way is only about 10 px wide, and the head would touch its far wall. Nobody gets back up at either.",meant=True),
h("bushes",R,[340,500,1700,1860],"NCL clumps of bushes stand for the clusters of the game map, for woods-not-hills. Each is moved at most 44 px, to stay off floors, walls, tunnels, names and towers. Where the land is narrow the clump is smaller than on the game map. MISS clusters without room are left out. Zfech Rise keeps its mountains."),
h("zfech-place",R,[765,850,1140,1050],"The mountains of Zfech Rise stand south-east of the game map's figure, and the name south-west of its printed place, as in the last run. The tunnel z1fa and its name take the room north of them.")]
import subprocess
o=open('scratch/n.txt').read().split()
for e in H: e['text']=e['text'].replace('NCL',o[0]).replace('MISS',str(int(o[2])-int(o[0])))
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
sg="Aydeewa Subterrane has ten tunnels here, so mg sets a sign at each and there are to be no leaders (E-12, an editors' rule of 2026-12-30). "
json.dump([
{"id":"F015","reply":"fixed","text":sg+"leader.z1fi is taken out, so only the two dashed sides are left at the tunnel. The preview shows no signs yet; if the finished map has none, this tunnel needs a slanted leader.","changed":["leader.z1fi","leader.z1fi.dot"]},
{"id":"F016","reply":"fixed","text":sg+"The leader with its bend and hook is taken out. The name moved down and its number line stands clear. No straight leader is drawn: the number line under the name leaves no room for one. The preview shows no signs yet.","changed":["exit.zone_line:z1f4"]},
{"id":"F017","reply":"partly","text":"The leader now leaves the dot at a slant and no longer runs beside the west wall. The name moved to (1390, 1387), so that its number line stands clear of Hazklah Islet and the grid line. The leader crosses the hollow's east wall as well as its south wall and the coast, because the new wood-edge walls close that side. mg's sign (E-12) is to take its place.","changed":["exit.zone_line:z1f2"]}],open('out/replies.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write(f"""# Wajaom Woodlands (51/0), decorator, round r0

## The remarks
- **woods-not-hills**: all hill stencils are gone. {o[0]} clumps of two or three bushes stand at the clusters of the game map, {int(o[2])-int(o[0])} clusters had no room. The mountains of Zfech Rise stay.
- **watchtowers**: Giwahb, Ghuluf and the eastern watchtower are their stencils, at the places asked for. The names stay, each dot lies inside its tower.
- **judenah-signal-tower**: the stencil stands with its foot at (1476, 1296), the dot in the foot.
- **whitegate-exit**: "Aht Urhgan / Whitegate" stands on the sea at (1810, 1024), with a link to zone 50, a leader to the tower and no arrow.
- **hollow-g9-drops**: two red arrows. The north-east one stands at (870, 1087), about 10 px from the spot asked for, where its head has room. The hills on the hollow are gone, and no bush stands there.
- **mamook-clearing-drop**: the arrow of the last run is unchanged.
- **leader-in-tunnel**, **leader-hook** (F015, F016): both leaders are taken out instead of redrawn. The editors' rule E-12 sets a sign at each tunnel to Aydeewa Subterrane and wants no leader, and it ranks above these remarks.
- **leader-beside-wall** (F017): partly. The leader is slanted now, but it also crosses the hollow's east wall, which is new.

## The ticket
- **Bush, signal tower** (#277): done, see above.
- **Map numbers** (#92): six names of Aydeewa Subterrane moved, so that each number stands clear and close to its name.
- **Signs** (#910): the four leaders drawn by hand are out, and the bushes keep clear of the tunnel ends.
- **Banner** (#411): Aht Urhgan's banner stands in the north-east at 70 %, the largest size with a free place. There was no small label to take out.

## Unsure of
- **The preview shows no signs**, only the names. I could not check how the signs look. If the finished map has none, the five tunnels round (800, 1300) need leaders again.
- Whether the north-east arrow of the hollow may stand 10 px from the tested spot.
- Several exit names and the name of Ghuluf Watchtower stand on the sea, as the land beside them has no room.
""")
