import json,re
F={x['id']:x for x in map(json.loads,re.findall(r'^\{"id": "F.*\}$',open('START.md').read(),re.M))}
pale=(set(F['F001']['ids'])|set(F['F007']['ids']))-{'wall-12'}
s=open('out/drawing.svg').read()
new={'wall-59':'M688,948 L682,954 L671,963 L676,968 L682,974 L694,975 L701,971 L702,962 L696,956 L694,951 Z',
'wall-61':'M598,1049 L606,1050 L610,1057 L611,1065 L607,1071 L602,1067 L600,1058 Z'}
for i,d in new.items(): s,n=re.subn(rf'(id="{i}"[^>]* d=")[^"]*',rf'\g<1>{d}',s); assert n==1
assert 'wall-98"' not in s
s=s.replace('<path id="wall-61"','<path id="wall-98" class="rm-s-wall" data-layer="walls" d="M561,938 L568,937 L575,943 L575,954 L568,958 L561,954 L558,946 Z"/>\n<path id="wall-61"',1)
pale.add('wall-98')
for i in pale: s,n=re.subn(rf'(<path id="{i}" class="rm-s-wall" data-layer="walls")',r'\1 data-unreached="1"',s); assert n==1,i
open('out/drawing.svg','w').write(s)
k=lambda x:int(x[5:]); P=sorted(pale,key=k)
json.dump([
{'id':'F001','reply':'partly','text':'The small islets named here are pale now, with data-unreached="1", all still drawn. Only wall-12 keeps its full line: F007 asks for that, because map 79/1 draws it full. So islet-2 still stands beside one full line. wall-32, which F007 names and this finding does not, is pale too.','changed':[i for i in P if i in F['F001']['ids']]},
{'id':'F002','reply':'fixed','text':'The islet in D-7 is drawn as wall-98. wall-59 and wall-61 have the size and shape of the game map. All three are pale, as the other small islets.','changed':['wall-59','wall-61','wall-98']},
{'id':'F007','reply':'fixed','text':'All lines named here have data-unreached="1", and so has wall-36, which F001 names. wall-12, wall-21, wall-23, wall-33, wall-37 and wall-38 keep the full coast.','changed':[i for i in P if i in F['F007']['ids']]+['wall-36']}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({'id':'pale-islets','for':['decorator','reviewer'],'text':'Small islets that only the game map has are pale on purpose (F001, F007). wall-12 in N-2 to N-3 is full although its neighbours are pale: F001 asks for pale, F007 for full as on map 79/1, and I followed F007.','applies_to':{'box':[556,76,1850,1290]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Report, map 79/2, round r0\n\nNo remarks and no findings were open.\n','''# Report, map 79/2, round r1

## This round
- F001, F007: the small islets are pale. wall-12 stays full, as F007 asks; F001 wanted it pale.
- F002: the islet in D-7 is added, and two islets west of Dvucca Isle have the size of the game map.
- The brief changed only by my own notes to the decorator. Nothing else in the drawing changed.

The rest is from round r0.
''').replace(', and the smallest specks of land in the sea','')
r=r.replace('## Unsure\n','## Unsure\n- Whether wall-12 is to be full or pale: F001 and F007 differ.\n')
open('out/report.md','w').write(r); print(len(pale))
