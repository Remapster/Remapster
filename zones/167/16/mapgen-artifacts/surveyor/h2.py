import json
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='chamber-basins':
        x['text']=x['text'].replace("are sunken basins,","are sunken basins, bottom at -6.2 yalm, about 6 below the ring; the data calls them unreached. They are")
h.append({"id":"mouth-slits","for":["cartographer","reviewer"],"text":"The thin white slits on both sides of the slanting chamber mouths are the door frames, cut open with the ledges over them. They are wall, not gaps: the mouth between them is the opening.","applies_to":{"box":[246,214,346,330]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
