import json
p='out/handoff.json'; h=json.load(open(p))
i=[x['id'] for x in h].index('loop-zone-lines')
h[i]={"id":"portal-ends-drawn","for":["decorator","reviewer"],"meant":True,
"applies_to":{"box":[1030,836,1200,956]},
"text":"By remark corridors-fade-behind-portals the bend that joined the two east corridors is left off, though the game's map and walkable.geojson have it. Floor and side walls of both corridors end at the portals, x 1136 (y 851 to 877 and y 915 to 941). The two context pieces behind them, x 1136 to 1184 with data-covered no, only fade out. The coloured waves across both corridors at x 1136 are the decorator's. The south-east room with its corridor and the balcony now has no drawn way to the rest of this map: people get there only through the south portal, from map 9/11. So exit z09w, which svgq reach calls not reachable, is meant. The room is reached floor and keeps full lines (F-03). This replaces the earlier note loop-zone-lines."}
for x in h:
    if x['id']=='narrow-doorways':
        a="there is no way from one to the other except the loop."
        assert a in x['text']
        x['text']=x['text'].replace(a,"no way on this map leads from one to the other.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
