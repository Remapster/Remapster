import json
p='out/labels.json'; j=json.load(open(p))
for l in j['labels']:
    if l['id'].startswith('teleport.undul'):
        l['label']['offset']=[57,80]; l['leader']['points']=[[38,48.5]]
    if l['id']=='place.outpost': l['label']['offset']=[58,-20]
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
R=[("F008","fixed","The link now runs from (1226, 1026) to (1244, 1052), the ridge's middle in the texture moved 1 px to the north-east. The way beside it is open at its full drawn width, and its wall shows whole. This departs from the points for J-8 in crystal-ridges-as-chains; the handoff says so.",["chain-corner"]),
("F009","fixed","A label Outpost stands on the snow field east of the buttresses, between the grid lines, close enough to need no leader. It has the type region, one smaller than building: a building label is 119 px wide and does not fit between the buttresses and the plateau's wall.",["place.outpost"]),
("F010","fixed","The dot is on the walked floor at (866, 968). The name stands in two lines on the plateau, and its leader crosses only wall-t4e779.",["teleport.undulating_confluence:288"]),
("F011","fixed","The dot is in the middle of the arm at (684, 753) and the leader is slanted, so it only crosses the cave's sides, three times, and runs along none. The name has not moved. The arm is only about 6 px wide there, so the dot nearly fills it.",["teleport.swirling_vortex:25"])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in R],open('out/replies.json','w'),indent=1,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='chains-over-walls':
        i=e['text'].index(' The one in J-8'); e['text']=e['text'][:i]+" The one in J-8 does not keep to the remark's points: it runs from (1226, 1026) to (1244, 1052), the ridge's middle in the texture and 1 px north-east, so that the way into the south cave stays open (F008)."
h=[e for e in h if e['id']!='teleport-dots']+[{"id":"teleport-dots","for":["reviewer"],"applies_to":{"box":[676,744,870,972]},"text":"The dots of the two teleport names stand a little off their markers on purpose: Misareaux Coast at (684, 753) in the middle of the cave's arm, not (682, 746) on its side (F011), and Escha - Zi'Tah at (866, 968) on the floor, not (851, 964) on the wall (F010)."}]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("decorator, round r0","decorator, rounds r0 and r1").replace("No open findings. The work is for the banner of the regeneration ticket and two remarks.","r0: the banner of the regeneration ticket and two remarks. r1: four findings.")
a=s.index("- J-8: the chain, on"); b=s.index("\n",a)
s=s[:a]+"- J-8: the chain does not keep to the points of crystal-ridges-as-chains. They put it over the way into the south cave; it now lies on the ridge's middle in the texture, 1 px farther north-east (F008)."+s[b:]
s=s.replace("chains through the given points.","chains through the given points, but for J-8 (F008).")
s=s.replace("## Kept\n","""## Findings of r1
- F008: the crystal link in J-8 is off the way into the south cave.
- F009: the outpost has its name, one type smaller than a building, as the field is narrow there.
- F010: Escha - Zi'Tah stands on the plateau, its dot on the floor.
- F011: the leader of Misareaux Coast is slanted, its dot in the middle of the cave's arm.

## Kept
""").replace("- The leader of Delkfutt's Tower crosses","- The dot of Misareaux Coast nearly fills the cave's arm, which is about 6 px wide.\n- The leader of Delkfutt's Tower crosses")
open(p,'w').write(s)
