import json
t=json.load(open('out/trim.json'))
g=t['trims'][0]
# tower centre, direction of the stairs (down), height of the tower's floor
T=[(188,228,'n',100.2),(276,228,'n',20.2),(252,268,'n',60.2),(220,300,'w',40.2),(268,324,'s',0.2),(308,260,'w',0.2)]
def box(c,v,d,a,b):
    # a..b: distance from the centre, positive down the stairs
    r={'n':[c-.9,v-b,c+.9,v-a],'s':[c-.9,v+a,c+.9,v+b],'w':[c-b,v-.9,c-a,v+.9]}[d]
    return [round(x,2) for x in r]
tg=[]
for c,v,d,f in T:
    tg.append({"source":"main","level":0,"box":box(c,v,d,2,7.9),"h":[round(f-11.4,1),round(f-2,1)]})
    tg.append({"source":"main","level":0,"box":box(c,v,d,-3.3,2),"h":[round(f-5,1),round(f+.4,1)]})
t['trims']=[g,{"name":"tower-stairs","why":"the stairways in the six towers, down to Pso'Xja: their lower ends lie under the ground around the towers, their upper ends under a hood in the tower",
 "target":tg,"ops":[{"op":"cut","above":3,"why":"the towers, the hoods over the stairs and the ground over their lower ends"}]}]
json.dump(t,open('out/trim.json','w'),indent=1)
