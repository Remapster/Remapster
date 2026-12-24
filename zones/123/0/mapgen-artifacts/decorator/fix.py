import json,math,re
L=json.load(open('out/labels.json'))
for l in L['labels']:
    if l['id'].endswith('z3f4'):
        l['label'].update(offset=[46,149],wrap=320)
        l['arrow']={'angle':62.0,'gap':4,'length':132}
        l['note']='exits.json: the exit label compose generates (rid:z3f4>z3g1, z3f6>z3g3); gamemap: printed at (1404, 1220); one name for the exits at y 1008 and 1072, south of the wood by Gemini Falls, nearer to where the game map prints it'
json.dump(L,open('out/labels.json','w'),indent=1)
a,b=(1225,1075),(1262,1130)
h=math.dist(a,b);ux,uy=(b[0]-a[0])/h,(b[1]-a[1])/h;c=(b[0]-8*ux,b[1]-8*uy)
t=open('out/decor.svg').read()
def sub(i,d):
    global t
    t,n=re.subn(rf'(<path id="{re.escape(i)}"[^>]* d=")[^"]*',lambda m:m[1]+d,t);assert n==1
sub('arrow.yhoator-2',f'M{a[0]},{a[1]} L{c[0]:.1f},{c[1]:.1f}')
sub('arrow.yhoator-2.head',f'M{b[0]},{b[1]} L{c[0]-uy*4.8:.1f},{c[1]+ux*4.8:.1f} L{c[0]+uy*4.8:.1f},{c[1]-ux*4.8:.1f} Z')
open('out/decor.svg','w').write(t)
H=json.load(open('out/handoff.json'))
H=[h for h in H if h['id']!='hidden-valley-leader']
for h in H:
    if h['id']=='exit-labels-moved': h['text']=h['text'].split(' The label of the two north exits')[0]+' The label of the two north exits stands south of the wood by Gemini Falls, so that this wood is whole.'
H.append({"id":"palms-left-out","for":["reviewer"],"text":"The game map has eight palms in the maze. They are left out on purpose, as remark no-palms asks, and nothing stands in their place.","applies_to":{"box":[710,870,1170,1480]}})
json.dump(H,open('out/handoff.json','w'),indent=1)
