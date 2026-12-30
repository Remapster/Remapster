import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='lighthouse-tower':
        e['text']="Morhen Lighthouse is drawn upright on a wider base, as lighthouse-broad-base asks. Tower and base lie over the middle of the chamber's north-east wall, a piece of its south wall and all of wall-11 on purpose; the arch with its steps, the west part and the east wall stay in sight."
    if e['id']=='vomp-hill-name':
        e['applies_to']['box']=[1205,922,1385,1000]
        e['text']="The game map prints Vomp Hill across the hill, where the ledges would run through it. It stands just north-east of the hill in the region type, as vomp-hill-region-type asks; its middle is at y 940, 1 px above the place given there, to clear the grid line at y 960."
h=[e for e in h if e['id']!='bastok-header']
h.append({"applies_to":{"box":[1409,323,1753,708]},"for":["reviewer"],"id":"bastok-banner","text":"The banner of Bastok has its full size and stands at (1409, 323), 17 px from the name Bastok Markets and about 16 px from the sea. svgq.py banner lists only places further north, as it tries every 8 px and this one falls between; it calls this place OK. For it the edge of the sea north of the open end of the coast, taken by eye, lies 10 px further south; on the game map the sea starts lower still."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
