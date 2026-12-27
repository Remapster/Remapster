import re,json
p='out/drawing.svg'; t=open(p).read()
el=lambda i: re.search(rf'<path id="{i}"[^>]*/>\n?',t).group(0)
def setd(i,d):
    global t
    s=el(i); t=t.replace(s,re.sub(r' d="[^"]*"',f' d="{d}"',s))
for i in ('floor-7','floor-15','ledge-6'): t=t.replace(el(i),'')
setd('wall-40','M802 1114 L803 1120 L798 1129 L795 1135')
setd('wall-41','M795 1135 L809 1140 L810 1152 L814 1155 L814 1160 L806 1164 L796 1161 L784 1165 L774 1160 L774 1151 L783 1143 Z')
setd('ledge-7','M986 1377 L998 1388')
for i in ('floor-11','floor-12'): s=el(i); t=t.replace(s,s.replace('/>',' data-covered="yes"/>'))
rock='M674 936 L678 935 L681 937 L682 941 L679 944 L675 944 L672 940 Z'
f=re.search(r' d="([^"]*)"',el('floor-1')).group(1); setd('floor-1',f+' '+rock)
a=el('wall-45'); w=lambda i,d:f'<path id="{i}" data-layer="walls" class="rm-s-wall" d="{d}"/>\n'
assert 'wall-46' not in t
t=t.replace(a,a+w('wall-46',rock)+w('wall-47','M814 1155 L820 1160 L825 1174 L826 1184'))
open(p,'w').write(t)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('cave-rock','shore-south')]
for e in h:
    if e['id']=='rocks-are-land':
        e['text']=e['text'].replace('Seven boulders','Boulders and high rocks')+' The same goes for the rock in the west cave at (677, 940) and the one on the islet.'
        e['applies_to']['box']=[670,933,1236,1166]
    if e['id']=='wreck':
        e['text']=e['text'].replace('The inner lines are the sides of the raised stern deck.','The one inner line is the front edge of the raised stern deck, open at the stairs beside it. Its sides are left without a line, as on the other maps with this ship.')
h.append({"id":"rock-south","for":["decorator","reviewer"],"text":"The closed outline at the south-west edge is a boulder between this map and 55/2, land and not floor: no way leads past it. The walkable floor of the data on its slope is left out on purpose. The coast goes on from it by (820, 1160) and (825, 1174) as wall-47, on the same points as before; a coast line of the decorator there should lie on it or go.","applies_to":{"box":[772,1131,830,1186]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
