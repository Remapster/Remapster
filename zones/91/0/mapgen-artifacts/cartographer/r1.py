import json,re
p='out/drawing.svg'; s=open(p).read()
def d(i): return re.search(rf'id="{i}"[^>]* d="([^"]+)"',s).group(1)
def setd(i,new):
    global s
    s=re.sub(rf'(id="{i}"[^>]* d=")[^"]+',lambda m:m.group(1)+new,s)
def rm(i):
    global s
    s,n=re.subn(rf'<path id="{i}"[^>]*/>\n','',s); assert n==1
t=lambda i,cut=0:' '.join('L'+q for q in re.findall(r'[\d]+,[\d]+',d(i))[cut:])
setd('ledge-9',d('ledge-9')+' L1105,1212 '+t('ledge-10')+' L1149,1264 '+t('ledge-11'))
setd('ledge-12',d('ledge-12')+' L1162,1175 L1166,1177 '+t('ledge-13',1)+' L1195,1207 L1198,1209 '+t('ledge-14',1))
setd('ledge-18',d('ledge-18')+' L887,1516 '+t('ledge-19'))
for i in (10,11,13,14,19): rm(f'ledge-{i}')
setd('wall-tbe288','M806,932 L806,950'); setd('wall-t290f6','M806,960 L806,977'); setd('wall-t59286','M829,986 L811,986')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ledges':
        e['text']="The rock ledges inside the field, ledge-1 to ledge-24 (10, 11, 13, 14 and 19 are gone: they are now part of ledge-9, ledge-12 and ledge-18). They follow the bare rock faces in the height map, 1.3 to 2.6 yalm high. The gaps between them and their open ends are places where the ground can be walked up."
h.append({"id":"lines-longer","for":["decorator","reviewer"],"applies_to":{"box":[802,930,1202,1524]},
"text":"Five ledge gaps are closed for F012: at (1105, 1211), (1149, 1264), (1163, 1175), (1195, 1207) and (887, 1516). Three field walls are longer for F013: (806, 932) to (806, 950), (806, 960) to (806, 977) and (811, 986) to (829, 986). Please check that no tree or label stands on these spots."})
json.dump(h,open('out/handoff.json','w'),indent=2)
