import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stage-outline':
        e['text']="The round stage is a landmark without paper fill, because people walk and fight on it. It is 0.4 yalm high and no barrier, so its outline is the lighter rm-s-decoration in place of rm-s-building (F001). The narrow gaps of 4 to 7 px to the tips of the three pillars are true to the texture map. The inner circle is the ring in the texture of its floor."
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The stage's outline is now rm-s-decoration, as the ring and the kerbs are. Shape and place are unchanged, the narrow gaps too.","changed":["stage"]},
{"id":"F002","reply":"fixed","text":"The third line now runs from wall to wall, from (753,780) to (851,709), along the real step edge and just north of the two piers.","changed":["stairs-upper"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index("- The stage's outline runs"); b=s.index("- The zone has other")
s=s[:a]+s[b:]
s=s.replace("map 180/0, round r0","map 180/0").replace("There were no remarks and no findings. ","There were no remarks. ")
s+="""
## Round r1

- **F001, fixed:** the stage has the lighter brown outline, so it no longer looks like a wall. Its shape is the same.
- **F002, fixed:** the third line of the upper steps runs from wall to wall. It passes about 3 px north of the two piers, where the real step edge is.
"""
open(p,'w').write(s)
