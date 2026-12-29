import json,sys
t=json.load(open('out/trim.json'))
t['trims'][0]['target']=[{"source":"main"}]
t['trims'][0]['ops']=[
 {"op":"cut","above":float(sys.argv[1]),"why":"x"},
 {"op":"notfloor","names":["root_*"],"why":"x"},
 {"op":"notfloor","box":[205,212,263.9,313],"h":[-17,10],"why":"x"},
 {"op":"notfloor","box":[263.9,212,310,264],"h":[-17,10],"why":"x"},
 {"op":"notfloor","box":[263.9,264,310,313],"h":[-7,10],"why":"x"}]
json.dump(t,open('scratch/n.json','w'))
