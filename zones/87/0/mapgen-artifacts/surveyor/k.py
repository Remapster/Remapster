import json
t=json.load(open('scratch/base.json'));o=t['trims'][0]['ops']
def k(why,ids): o.append({"op":"keep","ids":["0:%d"%i for i in ids],"why":why})
k("the Metalworks tower, drawn on the game map; no walkable floor under it",[234,239,457,458])
k("the five round tanks of the Metalworks, drawn on the game map; no floor under them",[452,453,454,455,456])
k("the Metalworks' outer wall round the tanks and north of the tower, drawn on the game map; no floor under it",[15,51,52,57,58])
k("chimneys and round towers beside the Metalworks, drawn on the game map; no floor under them",[227,228,221,222,223,224,225,226,229,230,231,232,233])
k("the two trestles from the Metalworks to the cliff, drawn on the game map; only water under them",list(range(247,266))+[466,467])
k("the cliffs along the river, its shore on the game map; no walkable floor under them",list(range(198,212))+[219,944])
k("shop buildings of Gold Street, gold on the game map; nobody walks inside",[266,274,341,359,269,277,344,273,358,364,309,348,290,296,299])
json.dump(t,open('out/trim.json','w'),indent=1)
