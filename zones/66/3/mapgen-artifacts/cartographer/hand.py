import json,re,subprocess
H=[]
def h(i,f,t,**a):
    e={"id":i,"for":f.split(),"text":t,"applies_to":{k:v for k,v in a.items() if k!='meant'}}
    if a.get('meant'): e["meant"]=True
    H.append(e)
h('corner-planks-drawn','decorator reviewer',"At the court corners a small plank (about 13 by 5 px) crosses the neck of each hollow, between the ledge and the rock: 22 planks. In the drawing the terrace runs on there as plain floor, and the ledge follows the plank's inner edge. The gap of about 4 px left between plank and rock is left out: with two walls round it, it would be a blot. The drops the tools report at these necks are these gaps. The planks can be drawn on top as thin boards.",box=[784,780,1140,1204])
h('west-strip','reviewer',"The short piece of terrace at the west wall has no plank on either side, unlike all others, so the ledges run right to the rock there. It is an island on purpose.",box=[786,884,802,911],meant=True)
h('plank-bridges-drawn','decorator reviewer',"The three plank bridges are on floor-L1 with solid edges; the game map has none of them. Two join the terrace to the ledge round the central rock, the third ends at a platform over the court. The ledges are open where a bridge lands.",box=[928,796,1086,964])
h('ramps','decorator reviewer',"The ledge is broken on purpose at the two ramps, here and at 902,1164 to 942,1184: they are slopes without steps, the ways from the court ground up to a terrace. The ledge lines beside them run out to a point.",box=[852,864,892,884])
h('banks','reviewer',"Round the inner corners of the north court and the central rock lie eight low banks, 1.5 to 2 yalms over the ground. Each has its ledge, open for about 14 px at one end, where the ground rises at about 28 degrees and can be walked.",box=[900,840,1082,1018])
h('hut','decorator reviewer',"A tall round hut with a closed double door stands here. It has no floor plan in the drawing: like the game map, the wall only bulges out round it, and the floor is plain. Without a landmark the bulge makes no sense. Its front is about at y 854.",box=[846,840,884,862])
h('central-rock','decorator',"The closed line in the middle of the north court is a high rock, no pit: paper inside, as on the game map.",box=[1000,872,1048,920])
h('east-cave-pit','decorator reviewer',"The hollow in the east cave is marked as a pit: about 2 yalms deep, its dark floor shows and nobody walks on it. The data calls it water, but the 3D view shows no surface, and the game map draws a closed shape in the colour of the land. If it is to be water, take off data-pit.",box=[1173,906,1206,932])
h('passages','reviewer decorator',"All four passages run through rock tunnels to a door. They are open here, although the game map closes the tunnels at the ends to 66/1, 66/6 and 66/8 and leaves out the tunnel to 66/4, and are kept solid (data-covered no), as all tunnels of this map are drawn openly. The door frames leave about 6.5 px of a tunnel that is 9 px wide between its lines; a jamb would show by 1 px, so none is drawn. The same holds for the doors at 896,992 and 1056,1088.",box=[1114,728,1252,744])
h('cave-bank','reviewer',"The short line in the north-east cave is a bank of up to 3 yalms. It ends in the open on purpose: north of it the ground is a slope.",box=[1168,732,1182,750])
o=subprocess.run(['./mgpy','svgq.py','reach'],capture_output=True,text=True).stdout
k=0
for m in re.finditer(r'  island ([\d.]+) yalm² at \S+, box ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',o):
    b=[round(float(x)) for x in m.groups()[1:]]
    if b[0]<790 and b[1]>880 and b[1]<890: continue
    print(m.group(0)); k+=1
    if float(m.group(1))<150: h(f'hollow-{k}','reviewer',"A hollow at a court corner, about 4 yalms under the terrace and 4 over the court: people only drop into it and out of it.",box=b,meant=True)
if 'handoff.json' : json.dump(H,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
