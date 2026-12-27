import json,re
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
S={
'exit.zone_line:z6n6':([966,476],[544,-90],'left',[90,-90],'none',400),
'exit.zone_line:z6n2':([1334,1866],[-159,-69],'center',None,None,240),
'hero':([941,384],[-289,-32],'right',[-32,-32],'dot',None),
'yoran-oran':([681,621],[-467,-109],'left',[-109,-109],'dot',290),
'koru-moru':([646,883],[-378,267],'left',[0,267],'dot',280),
'zonpa-zippa':([1376,621],[193,-121],'left',[121,-121],'dot',310),
'consulate-of-jeuno':([1427,763],[219,-107],'left',[107,-107],'dot',170),
'shantotto':([1421,923],[231,109],'left',[109,109],'dot',240),
'north-auction-house':([1233,1455],[223,-47],'left',[47,-47],'dot',330)}
A={'exit.zone_line:z6n6':(135,3,20),'exit.zone_line:z6n2':(90,14,84)}
for i,(a,o,al,pt,st,w) in S.items():
    l=L[i]; l['anchor']['map']=a; b=l['label']; b.update(offset=o,align=al,valign='middle')
    if w: b['wrap']=w
    else: b.pop('wrap',None)
    if pt: l['leader']={'points':[pt],'shape':'elbow','start':st}
    else: l.pop('leader',None)
    if i in A: l['arrow']=dict(zip(('angle','gap','length'),A[i]))
    if 'labels-dots-inside' not in l['note']: l['note']+='; placed as feedback labels-dots-inside asks'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
q='out/decor.svg'; s=open(q).read()
s,n=re.subn(r'class="rm-f-water"','class="rm-f-pond"',s); print(n); open(q,'w').write(s)
