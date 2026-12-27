import json,sys
p='out/trim.json'; d=json.load(open(p))
d['trims'][1]['ops']=[
 {"op":"cut","h":float(sys.argv[1]),"why":"everything over the foot of the gorge walls: ledges, bridges, chamber floors and the higher tunnels, so that the edge of the lava shows"},
 {"op":"keep","ids":["0:972","0:973"],"why":"the lava of the two chamber pools, which lies higher (27 and 47 yalms)"}]
json.dump(d,open(p,'w'),indent=1)
