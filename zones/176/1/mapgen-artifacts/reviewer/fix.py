import json
p='out/review-delta.json'; d=json.load(open(p))
f=d['new'][0]; f['ids']=['ledge-t5b001','ledge-1']
a=f['text'].index('Right: one'); b=f['text'].index('The files do not prove')
f['text']=f['text'][:a]+"Right: one rm-one-way on each side, tail on the walkway, head on the chamber floor: to the west across ledge-t5b001, to the east across ledge-1. The middle of the walkway is too narrow for the tail, so look for the spots at its wide north and south ends, and turn the arrow as the room asks; it must keep clear of the ponds, the dashed lines, the walls and the other edge. "+f['text'][b:]
json.dump(d,open(p,'w'),indent=1)
