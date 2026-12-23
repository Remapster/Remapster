import json
t=json.load(open('out/trim.json'));o=t['trims'][0]['ops']
t['trims'][0]['why']='the whole island and its two caves: one level of floor'
o.append({"op":"keep","names":["del_01"],"why":"Delkfutt's Tower, which the game map draws; it stands behind the walked floor"})
o.append({"op":"keep","names":["cry_line01_m","cry_line02_m","cry_line03_m"],"why":"the pale conduits on the snow, over the sea and in the caves; the game map draws them, and in the caves they close off floor nobody reaches"})
json.dump(t,open('out/trim.json','w'),indent=1)
