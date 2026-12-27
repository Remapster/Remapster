import re,math,json
p='out/decor.svg'; s=open(p).read()
def group(gid,body):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>).*?(</g>)'%gid,lambda m:m[1]+'\n'+body+'\n'+m[2],s,flags=re.S); assert n==1
L=[]
def st(i,d): L.append(f'<path id="stair-{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>')
n=0
for d in [f'M{x},1115 L{x},1125' for x in range(1154,1180,5)]+[f'M1179,{y} L1189,{y}' for y in [1113,1108,1103,1098,1093,1087,1082,1077,1072,1067,1062]]+[f'M{x},1051 L{x},1061' for x in range(1179,1153,-5)]:
    n+=1; st(n,d)
# one-way arrow, reduced to 45 % so that head and tail stay inside room and corridor
k=.45; w,h,ax,ay=[round(v*k,1) for v in(112,40,44,21)]
L.append(f'<use id="drop-arrow" data-layer="decorations" href="#rm-one-way" x="{1136-ax:g}" y="{1056-ay:g}" width="{w:g}" height="{h:g}" transform="rotate(180 1136 1056)"/>')
group('east-stairs','\n'.join(L))
L=[]
for x in range(1154,1180,5): n+=1; st(n,f'M{x},987 L{x},997')
group('upper-chamber','\n'.join(L))
d=''
def pt(r,a): t=math.radians(a); return f'{round(1024+r*math.cos(t))},{round(1024+r*math.sin(t))}'
for a in range(-90,270,60): d+=' M'+pt(7,a-22)+' L'+pt(13,a-9)+' L'+pt(13,a+9)+' L'+pt(7,a+22)+' Z'
group('round-hall',f'<path id="dome-feet" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{d.strip()}"/>\n<circle id="dome" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="1024" cy="1024" r="8"/>')
open(p,'w').write(s)
j=json.load(open('out/labels.json')); l=j['labels'][0]
l['arrow'].update(gap=40,length=84); l['label'].update(offset=[158,0],wrap=440)
l['note']='gamemap: printed at (1537, 993); exits.json: the exit label compose generates (rid:z5ca>z37f). On one line, as printed; the arrow starts past the end of the drawn way'
json.dump(j,open('out/labels.json','w'),indent=2,ensure_ascii=False)
