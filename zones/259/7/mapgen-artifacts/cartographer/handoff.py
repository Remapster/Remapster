import json
P='out/handoff.json'
h=json.load(open(P,encoding='utf-8'))
new=[]
for e in h:
    if e['id']=='basins-are-water':
        e['text']="The areas between the walkways and the outer basin walls have no floor on purpose: they are basins at -5 yalms, which the game map fills green as water. The basins join each other through the strips beside the walkways, see channels-run-on-beside-the-ways."
    if e['id']=='necks-simplified':
        e={"id":"channels-run-on-beside-the-ways","for":["decorator","reviewer"],
           "applies_to":{"box":[728,752,1200,1352]},
           "text":"Changed by the remark of this id. At the 14 places where a walkway goes through the wall between two basins, the channel now runs on along both sides of the walkway, as a strip 7 px wide and 16 px long, and joins the two basins. The strips are channel, not floor: the water has to go on through all 28 of them. Water that still ends at the basin walls leaves them dry. Middle of the walkway, in px, walkway from north to south: (800,960), (928,960), (1056,960), (1184,960), (928,1088), (800,1216), (1184,1216), (1056,1344); from west to east: (736,768), (992,896), (864,1152), (992,1152), (736,1280), (1120,1280). The small niches of about 4 px in the middle of the strips' outer sides are left out on purpose (W-07)."}
    new.append(e)
json.dump(new,open(P,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
