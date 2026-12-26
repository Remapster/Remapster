import json
p='out/trim.json'; d=json.load(open(p)); c=d['trims'][0]
def cut(b,w): return {"op":"cut","above":3,"box":b,"why":w}
c['ops']=[
 cut([184.5,178.5,191,191.5],"the rock over the north-west tunnel"),
 cut([296.5,184.5,310,191.5],"the rock over the tunnel to Buburimu Peninsula"),
 cut([178.5,321,191.5,327.5],"the rock over the south-west tunnel"),
 cut([226,323.3,230.8,332.2],"the cliff over the sloping way from the natural bridge down to the low beach"),
 {"op":"drop","names":["_pal_w03_h","_pal_w03b_h","_pal_w03c_h","_pal_w03d_h"],"why":"palms: their crowns hide the floor, and the game map draws none"},
 {"op":"drop","names":["cam_kabe"],"box":[265,225,267,227],"why":"the arch over the end of the pier: it hides the last planks"},
 c['ops'][-1]]
json.dump(d,open(p,'w'),indent=1)
