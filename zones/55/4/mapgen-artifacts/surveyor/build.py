import json
d=json.load(open('out/trim.json')); t=d['trims'][0]
t['ops']=t['ops'][:2]
nf=lambda **k: t['ops'].append(dict(op='notfloor',**k))
B="ground buried inside the boulder at the gate: the rock is solid, nobody gets in"
for b in ([198.2,236,205.3,243.5],[231,268.6,236.6,275.8],[243.7,271.6,248,276.4],[278.5,300.8,286.4,308],[289.6,298.6,296.4,305.8]):
    nf(box=b,h=[6.4,11.1],why=B)
nf(ids=["0:3950","0:3951","0:4023","0:1332","0:1333"],h=[9.8,22],why="tops of the boulders at the gates, 6 yalm and more over the way: nobody can reach them, the game map draws them as shapes")
nf(box=[236,275,244,293],h=[14,45],why="top of the west ridge: a hilltop nobody can reach")
nf(box=[284,292,292.5,315],h=[12,45],why="top of the east ridge: a hilltop nobody can reach")
nf(box=[238.3,281.2,241.8,283.4],h=[8,9.6],why="ground buried inside the west ridge")
nf(box=[286.2,297.2,289.8,299.4],h=[8,9.6],why="ground buried inside the east ridge")
nf(box=[313.6,303.4,320,312.5],h=[0,3.2],why="ground buried under the rock hump people walk over (0:1337)")
nf(box=[285,213,293.7,217.8],h=[2,8.3],why="ground buried under the rock slope to the east ship (0:1237)")
json.dump(d,open('out/trim.json','w'),indent=1)
t['ops'][-4]['box']=[236.8,279.7,243.3,283.5]; t['ops'][-3]['box']=[284.7,295.7,291.3,299.4]
C="deck inside the closed cabin under the stern deck: its door does not open and the data has no door there"
for b in ([191.3,275,201.7,285.5],[246.8,306.2,257.8,315.1],[273.6,204.7,279.2,214.2]): nf(box=b,h=[6.8,8.9],why=C)
S="ground buried under the boulder's foot in the gate: people walk over the rock at 4.7 yalm"
for b in ([193.3,236,202,244],[225.5,268.8,234.5,276.5],[247,272,255,278.4],[274.9,300.9,282.6,308.4],[292.5,298.6,301.5,305]): nf(box=b,h=[1,4.6],why=S)
H="ground buried under a rock hump people walk over"
for b,i in (([321.4,299.4,328.6,304.6],'0:1338'),([194,263.4,199.5,274],'0:1284'),([274.9,311.6,284.5,319.3],'0:1241')): nf(box=b,h=[0,3.5],why=f"{H} ({i})")
json.dump(d,open('out/trim.json','w'),indent=1)
