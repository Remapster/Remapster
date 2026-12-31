import json,re
K=.35
p='out/decor.svg'; t=open(p).read()
for id,x,y in (('one-way.east-ledge-north',1089,944),('one-way.east-ledge-south',1089,977)):
    s=f'<use id="{id}" data-layer="decorations" href="#rm-one-way" x="{x-44*K:.2f}" y="{y-21*K:.2f}" width="{112*K:.2f}" height="{40*K:.2f}" transform="rotate(90 {x} {y})"/>'
    t,n=re.subn(r'<use id="%s"[^>]*/>'%re.escape(id),s,t); assert n==1
open(p,'w').write(t)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id'] in ('east-steps-no-arrow','east-steps-one-way'):
        e['id']='east-steps-one-way'; e['for']=['reviewer']; e['applies_to']={'box':[1074,930,1102,992]}
        e['text']=("ledge-5 and ledge-6 at the east passage each have a one-way arrow pointing south, at 35 % of the stencil's size because the passage is only about 17 to 20 px wide (F008). "
          "Direction and drop come from stops.geojson, the height map and the cartographer's handoff east-passage-ledges. The steps are near the limit of what people can walk, and nobody has tried the drops in the game.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F008","reply":"fixed","text":"ledge-5 and ledge-6 each have a small one-way arrow pointing south, at 35 % of the stencil's size, anchored on the edge at (1089, 944) and (1089, 977). The second stands about 3 px west of the place you name, so that its head keeps clear of the east cliff. The head of the first ends more than 10 px above the tail of the second. The height map and stops.geojson agree on the direction; nobody has tried the drops in the game, which the handoff east-steps-one-way says.","changed":["one-way.east-ledge-north","one-way.east-ledge-south"]}],open('out/replies.json','w'),indent=2)
