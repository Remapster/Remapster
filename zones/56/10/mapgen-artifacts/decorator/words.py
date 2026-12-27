import json
R=[("F007","fixed","The pools beside the north bridge (water.pools) are rm-f-pond, and so are the west basin and the two pools beside the south bridge, now a path of their own, water.pools-south. The sea and water.inlet-north stay rm-f-water.",["water.pools","water.pools-south","water.sea"]),
("F008","fixed","All four banks have a red arrow, tail on the bank and head on the lower floor, clear of water. For 978,1243 I looked in the height map for the gentlest way up from the lower floor: its steepest part is about 49 degrees, against 49 to 52 at the other three banks. The slope to the south-west is no easier, so that arrow is in too; it crosses the east ledge, where there is most room.",["drop.bank-north","drop.bank-east","drop.bank-south-west","drop.bank-south"]),
("F004","fixed","The sea now runs on under the whole beach there, so the cove is filled up to wall-14.",["water.sea"]),
("F011","partly","Both rocks are drawn at the places you give, paper-filled and at half opacity. I cannot see the drawing of 56/8 from here, so their shapes are traced from the zone's geometry seen from above, and may differ from 56/8 by a few px. The south one is kept 2 px narrower on its west side, to stay clear of the shore. If they must be the same to the px, please send me the two paths of 56/8.",["rock.inlet-north","rock.inlet-south"])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in R],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='inlet-rocks']+[{"id":"inlet-rocks","for":["reviewer"],"text":"The two rocks in the north pool lie past this map's data. Their shapes come from the zone's geometry, not from the drawing of 56/8: compare the two (F011).","applies_to":{"box":[1064,888,1092,962]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("decorator, 56/10 Periqia, r0\n\nNo remarks and no findings came with this round.","decorator, 56/10 Periqia, r1\n\n## Findings of this round\n- F007, fixed: the five closed pools have the pond colour.\n- F008, fixed: a one-way arrow at each of the four banks. The way up at 978,1243 is about as steep as at the others, 49 degrees or more.\n- F004, fixed: the sea fills the cove.\n- F011, partly: both rocks are in, traced from the geometry, as the drawing of 56/8 is not in this folder.")
r=r.replace("All in the sea's colour, as it is one sea.","The sea and the northern pool have the sea's colour, the closed pools that of ponds.")
r=r.replace("- **Stairs**","- **Rocks**: two in the northern pool.\n- **One-way arrows**: one at each raised bank.\n- **Stairs**")
r=r.replace("- One-way arrows on the banks and in the three caves with a drop: nothing here says whether people can jump down.","- One-way arrows in the three caves with a drop: the way round the boulder leads down and up again.")
r=r.replace("## Unsure\n","## Unsure\n- Whether the two rocks match those of 56/8 closely enough.\n- That people can jump down from the banks is the finding's word; the data shows only that the way up is steep.\n")
open('out/report.md','w').write(r)
