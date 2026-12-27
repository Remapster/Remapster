import json
t=json.load(open('out/trim.json'))
for o in t['trims'][0]['ops']:
    if o['op']=='notfloor' and 'box' in o:
        o['box']=[164,190,382,352]
        o['why']="tops of door frames, drain outlets high in the walls and wall ledges: east of the entrance stairs the map is walked at -8 to 0.5 yalm, nothing above 3 is a way"
json.dump(t,open('out/trim.json','w'),indent=1)
