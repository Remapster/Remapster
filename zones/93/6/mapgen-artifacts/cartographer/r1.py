import json
old="M998,1044 L999,1038 L1005,1032 L1107,1032 L1113,1038 L1114,1044"
half=[(998,1044),(999,1038),(1005,1035),(1007,1030),(1015,1032),(1022,1034),(1028,1033),(1035,1030),(1042,1031),(1048,1035),(1054,1031)]
pts=half+[(2112-x,y) for x,y in half[::-1]]
new="M"+" L".join(f"{x},{y}" for x,y in pts)
s=open("out/drawing.svg").read()
assert s.count(old)==2
s=s.replace(old,new)
a='id="wall-2" class="rm-s-wall_built"'; assert a in s
s=s.replace(a,'id="wall-2" class="rm-s-wall"')
open("out/drawing.svg","w").write(s)
h=json.load(open("out/handoff.json"))
for e in h:
  if e["id"]=="arena-north-wall":
    e["text"]="The arena's north wall (wall-2) is bare rock, drawn natural and uneven although it stands beside planks, as on 93/4 and 93/5 (F001). Its two ribs at about x 1048 and 1064 are the rock's own shape. The deck stays laid floor, and its south edge stays straight."
json.dump(h,open("out/handoff.json","w"),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The north wall is now an uneven rm-s-wall along the rock's foot, with its two ribs, and the deck's floor follows it. ledge-1 is unchanged. 93/4 and 93/5 are not in this folder, so the shape comes from this map's texture and heights and was not compared with theirs. The short side walls south of the mouths (wall-3, wall-4) are not named and stay built.","changed":["wall-2","floor-3"]}],open("out/replies.json","w"),indent=1)
r=open("out/report.md").read()
r=r.replace("# Report, 93/6 Ruhotz Silvermines, r0\n\nThere were no remarks and no findings.\n","""# Report, 93/6 Ruhotz Silvermines, r1

## This round
- F001, fixed: the arena's north wall (wall-2) is an uneven natural line now, along the foot of the rock, and the deck's floor follows it. Nothing else changed.
- There were no remarks.
""")
r=r.replace("- Small nooks in the cave walls, and the rock ribs in the arena's north wall.","- Small nooks in the cave walls.")
i=r.index("- The arena's north wall is rock beside planks."); j=r.index("\n",i)
r=r[:i]+"- The arena's north wall was not compared with 93/4 and 93/5, whose drawings are not in this folder. The short side walls south of the mouths (wall-3, wall-4) stay built."+r[j:]
open("out/report.md","w").write(r)
