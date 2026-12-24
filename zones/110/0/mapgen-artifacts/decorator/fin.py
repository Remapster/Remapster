import json
ch=[f'cypress-{i}' for i in (4,5,6,7,8,10,11,14,16,17,21,22,24,25,26,30,32,33,35)]
json.dump([{"id":"F002","reply":"fixed","text":"The finding is right. No cypress lies over the road now, and no two overlap. cypress-5, cypress-6 and cypress-25 stand beside the road on their game map side. I removed cypress-24 instead of moving it: only about 20 px lie between the west branch and the massif, and the tree is about 47 px high at its smallest. That also frees cypress-27, which stays where it was. I checked all the trees and moved the others that touched or nearly touched the road too. cypress-14 is removed for the same reason: the strip between road and massif is about 19 px wide there and the tree 26. The gaps at cypress-5 and cypress-6 are narrow: both clear the road and the wall by only 0.5 to 1 px.","changed":ch}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='trees-shifted': e['text']="The cypresses follow the game map, each on its side of the road, moved up to about 40 px so that the taller stencil clears road and walls. Two trees of the game map are left out, at about (926, 1305) and (895, 970): the strip between road and massif is too narrow for the stencil there."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Decorator, map 110/0, round r0\n\nNo remarks and no findings were open.","# Decorator, map 110/0, round r1\n\n## This round\n- F002, fixed: no cypress lies over the road or another tree. 17 are moved or made smaller; cypress-14 and cypress-24 are removed, as the strip between road and massif is too narrow for them.\n- cypress-5 and cypress-6 clear the road and the wall by only 0.5 to 1 px.\n- The changed ledge-tf6445 touches nothing of the decor, and the way beside it is free.")
r=r.replace("and 35 cypresses beside it","and 33 cypresses beside it")
open('out/report.md','w').write(r)
