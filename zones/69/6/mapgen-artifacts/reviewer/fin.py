import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The ways, the seven passages and the three red arrows are right, and the new arrow at the end of the passage in J-9 is as the remark asks. The big cave is drawn emptier than it is: seven solid rocks that people walk round are left out (W-08), and the rock spur at its west end is cut short."
d['remarks']={"decorator:drop-behind-passage-j9":"followed"}
c=d['coverage']
c['H-8']="West part of the big cave, open to both tunnels; the frozen pool is plain floor, as it can be walked on. The rock spur at (1025, 1031) is drawn as floor: raised. The drop listed at (1018, 1014) is a thin ice spike."
c['I-8']="ledge-te43a8 meets both walls and the ice pillar is right, but seven solid rocks are drawn as floor and the red arrow's head lies on one of them: both raised. The tall drops listed at (1202, 1025) and (1146, 1068) are thin ice spikes."
c['H-7']="The north tunnel and its bend down to the big cave, open at full width; walls join. The rocks at (1009, 921) and (1039, 934) are 5 px thick, too slim for W-08. The drop listed at (1016, 933) is a thin ice spike."
c['G-9']="The south-west cave and the tunnel on to the east, closed walls all round and open ways. The two rocks at (881, 1113) and (910, 1126) are 5 px thick and low, too slim for W-08."
c['J-9']="The passage to 69/4 past _1xl is open; the two lines the doors check names are the tunnel's sides. The new small red arrow lies at its end, points out along the way and has floor free on both sides; the 3D view shows the drop just behind."
d['new']=[
{"role":"cartographer","cell":"I-8","box":[1122,986,1190,1062],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"Seven solid rocks in the big cave are drawn as open floor",
"text":"W-08 on the dungeon page (2026-12-30, after the last drawing): a rock that stands free in a cave and that people walk round has a closed outline with bare paper inside, from about 10 px across, also where the game map leaves it out. The big cave has seven, and the map shows only the ice pillar. In the height map they are steep all round and stand about 2 to 7 yalms over the floor; the 3D view (at 1136,1025, yaw 90) shows solid stumps. walkable.geojson runs across them, so it does not tell. Their steep part, in px: (1122,986) to (1136,998); (1178,994) to (1190,1008); (1122,1049) to (1136,1062); (1168,1050) to (1181,1062); (1136,1006) to (1146,1014); (1161,1008) to (1169,1018); (1136,1033) to (1146,1041). Right: one simple closed rm-s-wall round each, with the floor taken out inside, and no hole or pit mark. The floor between each rock and the cave wall stays open. The slimmer rocks elsewhere, about 5 px thick, and the thin ice spikes are not meant."},
{"role":"cartographer","cell":"H-8","box":[1014,1025,1034,1038],"ids":["wall-t40790"],"severity":"low","category":"correctness",
"title":"The rock spur at the west end of the big cave is cut 15 px short",
"text":"wall-t40790 turns back at about x 1017, but the rock goes on east to about (1032, 1033), 8 to 9 px thick, between y 1027 and 1036. In the height map it stands 2 to 11 yalms over the floor of 6.9, and the 3D view (at 1026,1022, yaw 200) shows it joined to the wall. The map has floor there. Right: the wall runs round the spur, and the way south of it stays open."},
{"role":"decorator","cell":"I-8","box":[1095,1000,1150,1026],"ids":["drop-big-cave"],"severity":"low","category":"correctness",
"title":"The head of the red arrow in the big cave lies on a rock",
"text":"A solid rock stands at (1136,1006) to (1146,1014), and the head of drop-big-cave reaches over it to x 1147. E-09 wants the head on the lower floor with room around it. Once the cartographer has drawn the rock, the arrow would cross its outline. Right: the arrow crosses ledge-te43a8 at about y 1023, between this rock and the one at (1136,1033) to (1146,1041), at about size 0.6, so that its tip ends before x 1135."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Report, review r0 of map 69/6, regeneration ticket #898

The remark drop-behind-passage-j9 is followed: the small red arrow stands at the end of the passage in J-9, and the 3D view of the zone shows the drop just behind it. Three new findings, all in the big cave: seven solid rocks drawn as floor (medium), a rock spur cut short (low), and the red arrow's head on one of those rocks (low).

## Routes

- Passage to 69/5 (E-7) to the big cave: F-7, F-8, G-8, then the north climb G-7, H-7, or the south climb G-8, H-8. Clear; the stair lines read as stairs.
- Passage to 69/5 (F-8) to the passage to 69/2 (H-10): G-8, G-9, H-9. Clear and open.
- Passage to 69/2 (H-10) to the lower big cave: H-9, I-9, I-8. Clear; the rocks there are missing: raised.
- West part of the big cave to the lower part: H-8, I-8, down the ledge. The arrow says down only; its head lies on a rock: raised. The spur in H-8 is short: raised.
- Lower big cave to the passage to 69/9 (I-7) and to the passage to 69/10 (J-8, J-7). Clear and open.
- Passage to 69/4 (K-7) to the big cave: J-7, J-8. Down only at ledge-1, as the arrow says.
- Lower big cave to the passage to 69/4 (J-9): I-9, J-9. The new arrow says that the way out is down only.

## What I am unsure of

- **The rocks**: earlier reviews did not raise them; the rule W-08 for free rocks is of 2026-12-30, after the last drawing. Three of the seven are 8 to 10 px across, right at the rule's "about 10 px". Slimmer ones, such as (1033, 1011) at 6 by 10 px, I left out.
- **Rocks on the other maps of the zone**: they may have the same gap. I see only this map.
- **One way only**: at ledge-te43a8 and ledge-1 the simulated walker found no way back up. The drop behind J-9 is judged from the 3D view and the remark. None was tried in the game.
- **Stairs in the two bends**: natural shelves, with clear lines across the climb in the texture. F-08 supports the stair lines; an editor may want them for built stairs only.
- **Short drops without a line**: the drops check lists 26. The four of almost 7 yalms are thin ice spikes. The others are 3.3 yalms at most, and I looked at the height map and not at each spot.
''')
