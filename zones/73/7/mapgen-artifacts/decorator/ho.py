import json
p='out/handoff.json'; d=json.load(open(p,encoding='utf-8'))
e=[x for x in d if x['id']=='platforms'][0]
e['text']="The five low platforms with blue-green tops are the stencil teleporter-aht-urhgan at 20 px, a little under its own 24 px, as the remark platform-stencil asks. This takes the place of the square with a ring from F001. The game map does not draw them. The pale blue disc belongs to the stencil and is not water."
json.dump(d,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
