import re
p='out/decor.svg'; s=open(p).read()
# drop what an earlier run of this script added
s=re.sub(r'<[^>]*id="(?:water|pillar|stair)\.[^>]*/>\n','',s)
def add(area,items):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%area,lambda m:m.group(1)+''.join(i+'\n' for i in items),s,count=1)
def along(pts,n):
    L=[((b[0]-a[0])**2+(b[1]-a[1])**2)**.5 for a,b in zip(pts,pts[1:])]; T=sum(L); out=[]
    for i in range(1,n):
        d=T*i/n
        for a,b,l in zip(pts,pts[1:],L):
            if d<=l: out.append((a[0]+(b[0]-a[0])*d/l,a[1]+(b[1]-a[1])*d/l)); break
            d-=l
    return out
def flight(name,segs):
    r=[]
    for a,b in segs:
        r.append('<path id="stair.%s-%d" data-layer="stairs" class="rm-s-stair" d="M%d,%d L%d,%d"/>'%(name,len(r)+1,round(a[0]),round(a[1]),round(b[0]),round(b[1])))
    return r
fan=lambda i,o:list(zip(along(i,4),along(o,4)))
west=[((x,920),(x,936)) for x in (638,633,628,623)]
west+=fan([(623,920),(616,913)],[(623,936),(617,936),(600,919),(600,913)])
west+=[((616,y),(600,y)) for y in (913,908,903,898,894,889,884,879)]
west+=fan([(616,879),(623,872)],[(600,879),(600,873),(617,856),(623,856)])
west+=[((x,872),(x,856)) for x in (623,628,633,638)]
south=[((872,y),(856,y)) for y in (1090,1095,1100,1105)]
south+=fan([(872,1105),(879,1112)],[(856,1105),(856,1111),(873,1128),(879,1128)])
south+=[((x,1112),(x,1128)) for x in range(879,960,5)]
add('west-stairs',flight('west',west)); add('south-stairs',flight('south',south))
pond=lambda n,d:'<path id="water.%s" data-layer="water" class="rm-f-pond" d="%s"/>'%(n,d)
pil=lambda n,x,y:'<circle id="pillar.%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="%d" cy="%d" r="3"/>'%(n,x,y)
add('northwest',[pond('basin-nw','M752,680 L739,662 L733,661 L725,669 L725,675 L744,688 A6 6 0 1 0 752,680 Z')])
hall=[(928,768),(896,784),(960,784),(928,800),(896,816),(960,816),(928,832),(1005,778),(992,746),(1030,736)]
add('great-hall',[pond('basin-ne','M1040,680 L1053,662 L1059,661 L1067,669 L1067,675 L1048,688 A6 6 0 1 1 1040,680 Z')])
add('southeast',[pond('basin-se','M1040,1048 L1053,1066 L1059,1067 L1067,1059 L1067,1053 L1048,1040 A6 6 0 1 0 1040,1048 Z')])
open(p,'w').write(s)
import json
l=json.load(open('out/labels.json')); e=l['labels'][0]
e['anchor']['map']=[1224,608]; e['arrow']={'angle':0.0,'gap':8,'length':84}
e['label'].update(align='left',valign='middle',offset=[108,0]); e['label'].pop('wrap',None)
json.dump(l,open('out/labels.json','w'),indent=2)
