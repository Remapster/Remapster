import json,sys
C=lambda b,w:{"op":"cut","above":3,"box":b,"why":w}
ops=[C([181,227.5,219,238],"the high ground over the north way, from the plateau to its bend"),
C([211.5,238,224,252],"the high ground over the north way, from its bend to the west hall"),
C([164,259.5,219,269.5],"the high ground over the south way, from its mouth on the plateau to its bend"),
C([211.5,269.5,224,296],"the high ground over the south way and the round chamber on it"),
C([224,240,411,316],"the rock roof of the two halls and of the ways east to the exit"),
{"op":"keep","names":["cry_line02_h","cry_line03_h"],"why":"the walls of crystal in both halls and in the high ground north of the plateau: the game map draws them, and next to no walkable floor lies under them"}]
if len(sys.argv)>1: ops.insert(0,C([138,250,157,262.5],"the upper edge of the cliff that hangs over the south-west corner of the plateau"))
json.dump({"format":"remapster-trim/2","trims":[{"name":"field","why":"the whole map: the plateau in the west with the high ground round it, and the cave ways and halls that lead to it, on one level, without what covers them","target":[{"source":"main","level":0}],"ops":ops}]},open("out/trim.json","w"),indent=1)
