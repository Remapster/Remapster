import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-12":"east rim nearly straight and unbroken, bamboo clear of it; clean","I-13":"south-east corner closed, bamboo clear of it; clean"})
d['summary']="One long grass arena with a closed rim and the bamboo wood whole all round it; the drawing is sound. The map still has no title, though the paper beside the wood has room for one at 80 %. That is for the title's placement, not for the wood."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[{"role":"compose","cell":"A-1","box":[88,88,646,193],"ids":[],"severity":"medium","category":"missing",
"title":"The map has no title, though one at 80 % fits beside the wood",
"text":"map.svg has a compass but no title. The remark ticket-2026-12-31 quotes title.json: no place is free along the edges, not even at 70 %. The finished map says otherwise. Measured on its picture, with 16 px kept from every plant and line, a title of 80 % (558 x 105 px) fits in the top left corner (for instance x 88 to 646, y 88 to 193), in the top right corner (from about x 1376) and in the bottom left corner. At 100 % (697 x 131 px) and at 90 % it fits nowhere. The wood is rightly left whole: in the 3D view the bamboo closes the north side without a gap, and the remark bamboo-round-the-rim wants it all round. Right would be the title at 80 % in the top left corner (N-12). Please check why the placement finds no room there. Its program and title.json are not in this folder, so the cause is not known here."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))
