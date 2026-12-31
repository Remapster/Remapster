import json,re
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The four findings for the decorator are fixed: the way into the south cave is open, the outpost has its name, and both teleport names have clear leaders. The banner of Jeuno stands as before. Only the question of a name for Dynamis - Qufim is left, for the editors."
d["remarks"]={}
d["new"]=[]
d["changes"]=[
{"id":"F008","status":"fixed","why":"At zoom 14 the link lies north-east of the way, along the ridge in the texture. The way is open at its full drawn width between two whole walls."},
{"id":"F009","status":"fixed","why":"Outpost stands on the snow between the buttresses and the plateau. At zoom 7 its letters are about 5 px or more from every line; the 2 px that labels reports are from its box. The smaller type is allowed where a building label does not fit (N-03)."},
{"id":"F010","status":"fixed","why":"The dot stands on the open snow at (866, 968), the name on the plateau, and the leader crosses only wall-t4e779."},
{"id":"F011","status":"fixed","why":"The leader is slanted and runs along no line; its dot is in the middle of the arm. It still crosses the cave's sides three times, which no leader from the north avoids. The arm is too narrow for more room round the dot."},
{"id":"F012","status":"open","why":"Nothing changed here. It waits for the editors: N-02 does not say whether the hieroglyphics of Dynamis count as a teleport."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
a=s.index('## The ticket')
s="""# Review r1 of map 126/0 (Qufim Island)

29 cells looked at again, after all 58 in r0. The four findings for the decorator are fixed, and there is no new one. One low finding stays open, for the editors.

"""+s[a:]
i=s.index('## Findings'); j=s.index('## Routes')
s=s[:i]+"""## Findings

- **F008, J-8, fixed:** the crystal link lies beside the way to Port Jeuno now, which is open at its full width.
- **F009, G-6, fixed:** the outpost has its name, in the type region, as a building label does not fit there.
- **F010, G-8, fixed:** Escha - Zi'Tah stands on the plateau, its dot on the open snow.
- **F011, E-5 and E-6, fixed:** the leader of Misareaux Coast is slanted and runs along no line.
- **F012, H-7, open, low, for the editors:** the way to Dynamis - Qufim has no name.

"""+s[j:]
for o,n in [
("The leader of Misareaux Coast raised.","The leader of Misareaux Coast crosses it and reads clearly (r1)."),
("The leader of Escha - Zi'Tah raised.","The dot of Escha - Zi'Tah stands on the way (r1)."),
("the link at its east mouth raised.","its east mouth is open beside the crystal link (r1)."),
("the finding asks for other points than Bev's remark gives. An editor may want to settle it.","it no longer keeps to the points of Bev's remark crystal-ridges-as-chains, but to the ridge in the texture, 1 px north-east. An editor may want to confirm that."),
("- **Reach:**","- **Outpost:** flagged by its box; the letters keep clear of the buttresses and the plateau.\n- **Leader of Misareaux Coast:** crosses the cave's sides three times, which no leader from the north avoids.\n- **Reach:**")]:
    assert o in s,o
    s=s.replace(o,n)
open('out/report.md','w').write(s)
