import json
p='out/trim.json'; t=json.load(open(p)); u=t['trims'][1]
w="the upper decks, at 19.2, of the storehouses in this part; their ground storey is at 16.3"
u['ops']=[{"op":"cut","above":3,"why":"the rock roof over the caves, as in street, so that the ways round about read the same"}]+[{"op":"cut","h":18.4,"box":b,"why":w} for b in ([178.7,217.7,186.6,238.6],[258.7,273.3,266.7,286.7],[293.3,273.3,301.3,286.7])]+[o for o in u['ops'] if o['op']=='drop']
json.dump(t,open(p,'w'),indent=1)
