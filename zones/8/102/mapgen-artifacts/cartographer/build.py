import re,subprocess,sys
src=subprocess.run([sys.executable,'scratch/trace.py'],capture_output=True,text=True).stdout.splitlines()
ring=eval(src[2].split(' ',1)[1]); hill=eval(src[3].split(' ',1)[1]); arch=eval(src[4].split(' ',1)[1])
ring=ring[:-1]
def rep(a,b,new):
    global ring
    i=ring.index(a); ring=ring[i:]+ring[:i]; j=ring.index(b); ring=new+ring[j+1:]
rep((1277,1083),(1283,1054),[(1277,1083),(1274,1070),(1275,1060),(1283,1054)])
rep((959,650),(951,617),[(958,648),(948,638),(951,617)])
rep((1246,1008),(1213,1006),[(1246,1008),(1234,1008),(1213,1006)])
rep((807,684),(784,690),[(807,684),(801,689),(784,690)])
rep((767,719),(765,751),[(767,719),(760,734),(767,741),(765,751)])
ring[ring.index((712,1208))]=(711,1208)
def seg(a,b):
    i=ring.index(a); r=ring[i:]+ring[:i]; return r[:r.index(b)+1]
SW_W,SW_E,SE_N,SE_S=(725,1185),(737,1186),(1295,1180),(1291,1186)
# ring runs: SW mouth west side -> tunnel -> east side -> south gully -> arena south -> east gully -> SE mouth south -> tunnel -> north side -> back
swt=[SW_W,(720,1194)]+seg((711,1208),(721,1236))+[(731,1197),SW_E]
south=[SW_E]+seg((742,1185),(1284,1184))+[SE_S]
set_=seg((1305,1192),(1326,1187))
north=[SE_N]+seg((1289,1173),(728,1180))+[SW_W]
i=set_.index((1353,1477)); s1=[SE_S]+set_[:i+1]+[(1362,1478)]
j=set_.index((1345,1439)); s2=[(1362,1457)]+set_[j:]+[SE_N]
ctx=[(1362,1478),(1369,1480),(1380,1493),(1387,1497),(1403,1496),(1412,1497),(1415,1467),(1400,1463),(1382,1466),(1368,1463),(1362,1457)]
d=lambda p,z=0:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
ledgeW=[(801,689),(808,701),(822,709),(846,706),(855,712),(860,730),(858,744),(849,752),(836,755)]
ledgeE=[(1234,1008),(1232,1013),(1225,1018),(1213,1020),(1200,1020)]
W='<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'
T='<path id="%s" class="rm-s-trail" data-layer="walls" d="%s"/>'
g=[]
g.append('<g id="gully" data-name="Boneyard Gully">\n<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="%s %s %s"/>'%(d(south+north,1),d(hill[:-1],1),d(arch[:-1],1)))
g+=[W%('wall-1',d(north)),W%('wall-2',d(south)),W%('wall-3',d(arch[:-1],1)),W%('wall-4',d(hill[:-1],1)),W%('ledge-1',d(ledgeW)),W%('ledge-2',d(ledgeE)),'</g>']
g+=['<g id="south-west-tunnel" data-name="South-west tunnel">','<path id="floor-2" class="rm-f-paper" data-layer="floor-L0" d="%s"/>'%d(swt,1),T%('wall-5',d(swt)),'</g>']
g+=['<g id="south-east-tunnel" data-name="South-east tunnel">','<path id="floor-3" class="rm-f-paper" data-layer="floor-L0" d="%s"/>'%d(s1+s2,1),
 '<path id="floor-4" class="rm-f-paper" data-layer="context" data-covered="yes" d="%s"/>'%d(ctx,1),T%('wall-6',d(s1)),T%('wall-7',d(s2)),'</g>']
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</defs>','</defs>\n'+'\n'.join(g)))
