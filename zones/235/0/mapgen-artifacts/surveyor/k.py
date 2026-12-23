import json
t=json.load(open('out/trim.json'))
K=[
 {"op":"keep","names":["main_tower*","big_pipe*","sidetower*","mini_tower*","con_roof_min","con_roof_big"],"why":"the Metalworks, its chimneys and tanks, drawn on the game map; no walkable floor under them"},
 {"op":"keep","ids":["0:16","0:17","0:47","0:97","0:53","0:54","0:59","0:60"],"why":"the wall round the Metalworks and its tanks, drawn on the game map"},
 {"op":"keep","names":["b_wborn*","s_woodborn","mill_sup"],"why":"the timber trusses from the Metalworks to the cliff, drawn on the game map; no walkable floor under them"},
 {"op":"keep","names":["02_gate"],"why":"the gate towers of the Port Bastok bridge, drawn on the game map"},
]
for l in t['layers']:
  l['ops']=[o for o in l['ops'] if o['op']!='keep' and not (o['op']=='drop' and '0:599' in o.get('ids',[]))]
  l['ops'][1:1]=[dict(k) for k in K]
  if l['name']=='street': l['ops'].insert(5,{"op":"keep","ids":["0:599","0:595"],"why":"the two market tents, drawn on the game map; they hide only a few square yalms of paving"})
json.dump(t,open('out/trim.json','w'),indent=1)
