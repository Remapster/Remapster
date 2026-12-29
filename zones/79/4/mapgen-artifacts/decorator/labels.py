import json
L=json.load(open('out/labels.json'))
e=[l for l in L['labels'] if l['type']=='exit'][0]
e['anchor']={'map':[944,1120]}
e['arrow']={'angle':90.0,'gap':8,'length':44}
e['label'].update(align='center',offset=[0,160],valign='middle',wrap=320)
e['note']='exits: zone line z27m at (993, 1104); the anchor stands where the drawn way past it ends, (944, 1120), so that the arrow starts there; the name is in the sea south of the isle, as west of it it would cross two coasts'
L['labels']=[e,
 {'id':'region.hediva-isle','type':'region','anchor':{'map':[1140,766]},'label':{'text':'Hediva Isle','offset':[98,0],'align':'center','valign':'middle'},'note':'gamemap: printed at (1237, 768), half over the coast; kept there, wholly beside the isle, as the land has no room for it'},
 {'id':'region.azouph-isle','type':'region','anchor':{'map':[332,1408]},'label':{'text':'Azouph Isle','offset':[0,0],'align':'center','valign':'middle'},'note':'gamemap: printed at (332, 1408)'}]
json.dump(L,open('out/labels.json','w'),indent=1,ensure_ascii=False)
json.dump([
 {"id":"inlet-prong","for":["cartographer"],"text":"At the inlet in the north-west of Azouph Isle the game map draws a narrow prong of water: its upper side runs from (116, 682) to (140, 706), its lower side from about (140, 706) by (128, 702) to (108, 703). wall-15 has only the upper side, and its piece from (108, 703) to (104, 691) shuts the prong off, so the upper side stands alone on land. Suggested: 104,691 116,682 126,694 140,706 128,702 108,703 90,722 64,748. The water stops at the line as drawn now, and can fill the prong once the line is changed.","applies_to":{"box":[60,674,146,752]}},
 {"id":"west-inlets-water","for":["reviewer"],"text":"The two small inlets at the west edge (y 599 to 748 and y 833 to 884) are drawn as water. The game map is faint there: the middle one and the tip of the northern one are a little bluer than the land, the rest of the northern one is not clear. A short coast line at (64, 599) to (86, 606) closes the northern one at the top, where the game map's line fades.","applies_to":{"box":[60,590,146,890]}},
 {"id":"hills-moved","for":["reviewer"],"text":"Some hills of the game map stand up to about 60 px from their printed place, or are drawn as one where two overlap, because the floor of the north and the east basin, which the game map lacks, or the hollow's true shape lies there.","applies_to":{"box":[1064,744,1236,1062]}},
 {"id":"exit-arrow-place","for":["reviewer"],"text":"The arrow to Alzadaal Undersea Ruins starts at the south end of the way past the exit (944, 1120), not at the zone line (993, 1104), and points south as the tunnel does there. The name stands in the sea, clear of both coasts.","applies_to":{"box":[780,1100,1110,1344]}}
],open('out/handoff.json','w'),indent=1)
