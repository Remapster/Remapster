import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='bush-spread':
        e['text']="compose places the bushes, and any change to an outline or a label scatters all of them anew. The outlines of thicket-m-1, thicket-m-2, thicket-m-5 and thicket-m-17 were adjusted for a clean spread. thicket-m-13 and thicket-m-16 have no bush of their own, as the name Mamool Ja Staging Point (remark staging-point-name) takes their land; thicket-m-17 has one small bush between two names. Bushes that stand off the middle of their outline come from compose."
h+=[{"id":"whitegate-name-east","for":["reviewer"],"applies_to":{"box":[1010,1346,1290,1384]},"text":"Aht Urhgan Whitegate (remark whitegate-name) stands east of the camp, its left edge 40 px from the Runic Portal at (1016,1352), on one line and without a leader. West of the camp the coast is too near: on two lines its first letter lies in the sea. So it stands between the two Mamool Ja names, smaller and paler than both."},
{"id":"staging-name-grid","for":["reviewer"],"applies_to":{"box":[1062,1278,1234,1345]},"text":"The labels report says the grid line y 1344 runs through Mamool Ja Staging Point. Its place is the one the remark staging-point-name gives; the box passes the line by 1 px, and only the tails of the two g reach it."}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False); open('out/handoff.json','a').write('\n')
