import json
f=lambda i,w: dict(id=i,status='fixed',why=w)
json.dump({"format":"remapster-review-delta/1",
"summary":"The six maps read as one zone. Basins, warp platforms, shut side ways and small side rooms are drawn alike on all maps that have them, and the steps go on across the passages from 178/1 to 178/2 and to 178/15. No finding is left open.",
"new":[],"changes":[
f('F012','All eight flights have four stair lines between the sides of the ledge, as on 178/4, and the foot is open.'),
f('F013','Both flights have their four stair lines, as on 178/4, and the foot is open.'),
f('F014','Both flights have their four stair lines, as on 178/4, and the foot is open.'),
f('F015','Both outlines have a round end in the hall, a neck and a wider far end, and the brown fill is gone. They read as the basins of the other maps.'),
f('F016','Both basins have the pond colour up to their line, as on the other four maps.'),
f('F017','The wall runs straight past the doorway in all five halls and the stubs behind are pale, as on 178/2.'),
f('F018','Stair lines cross both ways from the passage round the bend to its end, and go on from those of 178/1 in the same style.'),
f('F019','Stair lines turn with the spiral from its foot up to the ledge, in the same style as on 178/1.'),
f('F020','All 24 small rooms have eight sides and read as the ones on 178/1.')]},
open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
