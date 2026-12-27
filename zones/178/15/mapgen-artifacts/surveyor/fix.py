import json
p='out/handoff.json'; d=json.load(open(p))
for x in d:
    if x['id']=='spiral-room':
        x['text']=x['text'].replace("Short strokes across the ramp in the halls trim are steps, not walls.","Short strokes that reach in from the outer wall, as at (245, 280), (264, 283) and (267, 265), cross the ramp people walk on: no walls. In the lower-way trim two lines run side by side round the middle: the inner one is the edge people see, the outer one is the end of the floor under the ramp. The loose pieces in a ring round that trim's south and east are floor slabs behind the ramp's outer wall, no way.")
    if x['id']=='corner-alcoves':
        x['text']="At (173, 225), (339, 225), (173, 319) and (339, 319). "+x['text']
json.dump(d,open(p,'w'),indent=1)
