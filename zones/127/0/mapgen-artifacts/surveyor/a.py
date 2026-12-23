import json
t={"format":"remapster-trim/2","trims":[{"name":"field","why":"the whole map: the plateau in the west with the high ground round it, and the cave ways and halls to it, on one level, without the caves' roof","target":[{"source":"main","level":0}],
"ops":[
{"op":"cut","above":3,"box":[180,226,411,316],"why":"the rock over the cave ways and halls, from the plateau's east edge to the exit"},
{"op":"keep","names":["cry_line02_h","cry_line03_h"],"why":"the walls of crystal at the back of both halls and in the high ground north of the plateau: the game map draws them, and they hide no walkable floor"}]}]}
json.dump(t,open("out/trim.json","w"),indent=1)
