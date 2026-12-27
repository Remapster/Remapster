import re,json
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'(<circle id="hut-(?:north|south)-pillar-\d" )data-layer="decorations" class="rm-f-paper rm-s-decoration"',r'\1data-layer="decorations" class="rm-f-paper rm-s-building"',s); assert n==16
c=lambda i,x,y,r:f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>'
def rep(i,new):
    global s
    s,n=re.subn(rf'<rect id="{i}"[^>]*/>',lambda m:new(m[0]),s); assert n==1,i
rep('stones-north-1',lambda m:m+'\n'+c('stones-north-1-pillar',902,774,4))
rep('stones-great-1',lambda m:m+'\n'+c('stones-great-1-pillar',1134,1118,4))
rep('stones-north-2',lambda m:c('stones-north-2',890,779,4.5))
rep('stones-north-5',lambda m:c('stones-north-5',913,751,4.5))
rep('stones-great-4',lambda m:c('stones-great-4',1158,1114,4.5))
rep('stones-great-2',lambda m:c('stones-great-2',1123,1103,4.5)+'\n<rect id="stones-great-5" data-layer="landmarks" class="rm-f-paper rm-s-decoration" x="1119" y="1108" width="8" height="7"/>')
open(p,'w').write(s)
json.dump([
{"id":"F003","reply":"fixed","text":"All sixteen pillars now have rm-s-building.","changed":[f"hut-{h}-pillar-{i}" for h in("north","south") for i in range(1,9)]},
{"id":"F004","reply":"fixed","text":"Each of the two blocks carries a circle of radius 4 for its pillar. stones-great-2 is now two stones, a round one to the north and a square one (stones-great-5) to the south. stones-great-4 is round. Of the other small stones, stones-north-2 and stones-north-5 are round in the texture and are now circles; stones-north-3, stones-north-4 and stones-great-3 are square there and stay so. I cannot see 160/2 from here, so the likeness rests on your description.","changed":["stones-north-1-pillar","stones-great-1-pillar","stones-great-2","stones-great-5","stones-great-4","stones-north-2","stones-north-5"]}
],open('out/replies.json','w'),indent=1)
open('out/report.md','a').write("""
## Round r1

- F003: the sixteen hut pillars have the dark line of the walls.
- F004: the two big blocks carry their round pillar; four small stones are circles, four are square, as in the texture. The likeness to 160/2 rests on the finding's description, as that map is not in this folder.
""")
