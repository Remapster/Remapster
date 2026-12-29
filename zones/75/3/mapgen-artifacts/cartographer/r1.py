import json
p='out/handoff.json'; H=json.load(open(p))
for e in H:
    if e['id']=='columns-left-out':
        a=', and five thinner ones in the middle chamber)'; assert a in e['text']
        e['text']=e['text'].replace('in the middle of the four halls and of four chambers'+a,'in the middle of the four halls and of four chambers)')
H.append({'id':'cross-walls','for':['decorator','reviewer'],'text':'The cross in the middle chamber is four high panel walls between five thin columns; a player walks round it. The game map does not draw it. The columns at its ends and its middle have no shape of their own.','applies_to':{'box':[1009,945,1039,975]}})
json.dump(H,open(p,'w'),indent=1)
json.dump([{'id':'F001','reply':'fixed','text':'Drawn as two built walls that cross, (1011,960) to (1037,960) and (1024,947) to (1024,973). The 3D view shows the four high panels between the columns. I had taken them for columns only.','changed':['wall-1','wall-2']}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace('round r0\n\nThere were no remarks and no findings.','round r1\n\n## This round\n\n- F001, fixed: the middle chamber now has its cross of walls, `wall-1` and `wall-2`. I had taken it for five columns with nothing between them. The game map does not draw it. In 3D I looked at five other chambers of the west half, and none has such a cross.\n- Nothing else in the drawing changed. There were no remarks.')
open(p,'w').write(s)
