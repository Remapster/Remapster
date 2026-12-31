import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id']=='platforms-not-on-gamemap':
        e['text']=("The five teleporter platforms, one in the centre of each hall and one in the middle room, are the stencil teleporter-aht-urhgan at 20 px instead of its own 24, as the remark platform-stencil asks. "
        "The game map leaves them out; they are drawn on purpose. The blue disc is the stencil's own and is not water. The wider gold plate round the platforms of the four halls, about 28 px, is plain floor and is no longer outlined.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
