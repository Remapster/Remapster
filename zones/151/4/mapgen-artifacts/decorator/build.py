import re,math,json
g={}
def a(k,s): g.setdefault(k,[]).append(s)
def dot(k,i,x,y,r): a(k,f'<circle id="{i}" data-layer="decorations" class="rm-f-ink_deco" cx="{x}" cy="{y}" r="{r}"/>')
a('arena','<path id="water.channel-west" data-layer="water" class="rm-f-water" d="M976,781 L982,781 L982,815.5 L976,815.5 Z"/>')
a('arena','<path id="water.channel-east" data-layer="water" class="rm-f-water" d="M1002,781 L1008,781 L1008,815.5 L1002,815.5 Z"/>')
n=0
for x in (979,1005):
  for y in (786.5,794.5,802.5): n+=1; dot('arena',f'bowl-channel-{n}',x,y,1.6)
n=0
for x in (945.5,957.5,1026.5,1038.5):
  for y in (729.4,743.6): n+=1; dot('arena',f'bowl-bridge-{n}',x,y,1.6)
dot('middle-platform','bowl-spur-west',959.5,768,2.5); dot('middle-platform','bowl-spur-east',1024.5,768,2.5)
n=0
for side in (1,-1):
  for ang in (160.5,138.5,117.5):
    n+=1
    p=[(992+side*78*math.cos(math.radians(t)),736+78*math.sin(math.radians(t))) for t in (ang+9,ang-9)]
    rot=(ang+90) if side==1 else (90-ang)
    a('arena',f'<path id="nest-{n}" data-layer="decorations" class="rm-s-detail" d="M{p[0][0]:.1f},{p[0][1]:.1f} A12.2,15 {rot%180:.1f} 0 {1 if side==1 else 0} {p[1][0]:.1f},{p[1][1]:.1f}"/>')
a('trap-room','<circle id="trap-shrine" data-layer="landmarks" class="rm-s-detail" cx="992" cy="856" r="2"/>')
a('trap-room','<path id="trap-floor" data-layer="decorations" class="rm-s-decoration rm-c-one_way" d="M988,861 L996,861 L996,868 L988,868 Z"/>')
a('trap-room','<path id="trap-floor-arrow" data-layer="decorations" class="rm-f-one_way" d="M990,863 L994,863 L992,866.5 Z"/>')
for i,(x,y,r) in enumerate([(992,960,2.5),(992,992,2.5),(943.5,992,2.5),(1040.5,992,2.5),(992,1039,2.5),(983,924,1.6),(1001,924,1.6)],1): dot('cross-halls',f'bowl-hall-{i}',x,y,r)
s=open('decor.svg').read()
for k,v in g.items(): s=re.sub(rf'(<g id="{k}"[^>]*>)\n',lambda m:m[1]+'\n'+'\n'.join(v)+'\n',s,count=1)
open('out/decor.svg','w').write(s)
json.dump({"units":"px","labels":[{"id":"trap-floor","type":"door","anchor":{"map":[996,864]},
 "label":{"text":"Trap Floor","offset":[44,0],"align":"left","valign":"middle"},
 "leader":{"points":[],"shape":"straight","start":"none"},
 "note":"brief: 'The trap floor (door _478) drops to the corridor'; the game map stops south of here and prints no names"}]},open('out/labels.json','w'),indent=1)
