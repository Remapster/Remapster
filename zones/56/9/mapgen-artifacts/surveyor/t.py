import json
t=json.load(open('out/trim.json'))
b=t['trims'][1]
b['name']='under-decks'
b['why']='the same cave without the storehouse decks and the two rope bridges, to show the floor under them'
b['target']=[{"source":"main","level":0}]
b['ops']=[t['trims'][0]['ops'][0],
 {"op":"cut","h":18.6,"box":[177,257,191,267],"why":"the two storage decks at 19.2 in the storehouse, over walkable floor at 15.4 to 16.9"},
 {"op":"drop","box":[206,262,210,282],"h":[12.4,19.3],"names":["psi_h_hasi*"],"why":"the north-south rope bridge at 13.1, over the cave floor"},
 {"op":"drop","box":[214,286,234,290],"h":[12.4,19.3],"names":["psi_h_hasi*"],"why":"the east-west rope bridge at 13.1, over the cave floor"}]
json.dump(t,open('out/trim.json','w'),indent=1)
