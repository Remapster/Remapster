import json,re
B='data-layer="landmarks" class="rm-f-paper rm-s-building"'
L='data-layer="landmarks" class="rm-s-decoration"'
def use(i,n,x,y,s=1.0,layer='decorations'):
    st=json.load(open('style/stencils.json'))[n]; w,h=st['size_px'];a,b=st['anchor_px']
    return f'<use id="{i}" data-layer="{layer}" href="#rm-{n}" x="{x-a*s:.1f}" y="{y-b*s:.1f}" width="{w*s:.1f}" height="{h*s:.1f}"/>'
# each camp wall: corners as in drawing.svg; long sides are found, then lines at 1/4 and 3/4 mark the rock ends
W={'g8-west':[(870,1026),(858,1021),(846,1050),(858,1055)],'g8-east':[(902,1052),(887,1052),(887,1086),(902,1086)],
'g8-h8':[(965,1038),(952,1038),(953,1074),(966,1074)],'h8':[(980,981),(971,992),(996,1011),(1005,1000)],
'g9':[(905,1102),(895,1114),(919,1136),(929,1124)],'h9':[(1063,1080),(1051,1074),(1037,1102),(1049,1108)],
'f7':[(786,924),(777,918),(762,938),(771,944)]}
camp=[]
for n,p in W.items():
    d='M'+' L'.join(f'{x},{y}' for x,y in p)+' Z'
    m=lambda a,b,t:(round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))
    ln=' '.join('M%d,%d L%d,%d'%(m(p[1],p[2],t)+m(p[0],p[3],t)) for t in(.25,.75))
    camp+=[f'<path id="camp-wall.{n}" {B} d="{d}"/>',f'<path id="camp-wall.{n}.ends" {L} d="{ln}"/>']
camp+=[use('rock.g8','rock',895,1032),use('rock.h8','rock',1056,1066,.95),use('rock.h9','rock',1028,1126,.92)]
upper=[f'<path id="tower.h6" {B} d="M1058,826 L1052,836 L1062,842 L1068,832 Z"/>',f'<path id="tower.h6.top" {L} d="M1058,826 L1062,842 M1052,836 L1068,832"/>',
f'<path id="fort.i6" {B} d="M1112,822 L1130,822 L1130,834 L1125,837 L1117,837 L1112,834 Z"/>',
use('conifer.h7','conifer',1003,898)]
snow=[f'<path id="tower.i7" {B} d="M1176,953 L1176,965 L1188,965 L1188,953 Z"/>',f'<path id="tower.i7.top" {L} d="M1176,953 L1188,965 M1188,953 L1176,965"/>',
use('conifer.i7','conifer',1197,919),use('conifer.j7','conifer',1210,966,.92)]
castle=[f'<path id="castle-gate.north" {B} d="M519,917 L530,926 L534,938 L514,938 L514,917 Z"/>',f'<path id="castle-gate.south" {B} d="M534,949 L533,958 L528,963 L519,971 L514,971 L514,949 Z"/>']
east=[f'<path id="gate.k9.north" {B} d="M1340,1156 L1348,1156 L1348,1164 L1340,1164 Z"/>',f'<path id="gate.k9.south" {B} d="M1340,1171 L1348,1171 L1348,1179 L1340,1179 Z"/>']
s=open('decor.svg').read()
for g,v in {'camp':camp,'upper-fields':upper,'snowfield':snow,'castle-gate':castle,'east-ways':east}.items():
    s,k=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',s); assert k==1
open('out/decor.svg','w').write(s)
j=json.load(open('out/labels.json'))
for l in j['labels']:
    e='136'==str(l['link']['zone'])
    l['arrow']['gap']=46 if e else 58
    l['label']['offset']=[142,-37] if e else [-154,-37]
    l['note']=('gamemap: printed at (1630, 1200); ' if e else 'exits: ')+'exits.json; arrow starts where the drawn way ends, '+('text moved up, clear of the grid line at y 1216' if e else 'text moved up, clear of the grid line at y 960')
json.dump(j,open('out/labels.json','w'),indent=1)
