import json
p='out/drawing.svg'; L=open(p).read().split('\n')
def sub(i,a,b):
    for k,l in enumerate(L):
        if f'id="{i}"' in l:
            assert l.count(a)==1,(i,a,l.count(a)); L[k]=l.replace(a,b); return
    raise SystemExit(i)
sub('wall-t329dc','L1190,874','L1190,877 L1190,874')
sub('floor-8','L1190,874','L1190,874 L1190,877')
sub('wall-t74f52','L1250,862','L1250,862 L1251,865')
sub('floor-9','L1250,862','L1250,862 L1251,865')
k=[i for i,l in enumerate(L) if 'id="wall-t329dc"' in l][0]
L[k+1:k+1]=['<path id="ledge-t89063" data-layer="walls" class="rm-s-wall" d="M1178,876 L1184,877 L1190,877"/>','<path id="ledge-12" data-layer="walls" class="rm-s-wall" d="M1242,870 L1246,868 L1251,865"/>']
open(p,'w').write('\n'.join(L))
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='two-halves': e['text']+=' Two ledges also cross the tunnels beside the hall (see ledges-one-way).'
h.append({"id":"ledges-one-way","for":["decorator","reviewer"],"text":"Two ledges run across a whole tunnel, from wall to wall. ledge-t89063 at y 877: the hall is the higher side, the tunnel to exit z442 is 1.3 to 1.7 yalm lower. ledge-12 from (1242, 870) to (1251, 865): the tunnel to door _441 is the higher side, the hall is 1.3 yalm lower. The way is cut there only for people coming from the lower side. The walkable data does run on across both steps, but the heights show a rock face over the climb of 1.0 with no ramp beside it.","applies_to":{"box":[1176,796,1256,900]},"meant":True})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Measured again at 1 px steps or closer: both rock faces run from wall to wall, 1.1 to 1.7 yalm high, with no ramp at the sides. One natural ledge line across each tunnel, ending on points of the walls beside it; the floor goes on at both sides. The walkable data does run on across both steps, which the handoff ledges-one-way says too.","changed":["ledge-t89063","ledge-12","wall-t329dc","wall-t74f52","floor-8","floor-9"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r0\n\nThere were no remarks and no findings. This is the first drawing.','rounds r0 and r1\n\n## Round r1\n- F001, fixed: a ledge line now runs across each of the two tunnels beside the north-east hall, at y 877 on the way to exit z442 and from (1242, 870) to (1251, 865) before door _441. The rock faces are 1.1 to 1.7 yalm high, wall to wall, with no ramp. In r0 these two traced lines were left out by mistake. The rest of the drawing is unchanged.')
r=r.replace('- Traced lines across the ways at both doors, near (1248, 868) and near (1184, 876) are left out. So are those','- Traced lines across the ways at both doors are left out. So are those')
r=r.replace('crystals, a small thing in the idol chamber and steps in the open ways.','crystals and a small thing in the idol chamber.').replace('`drops`: 12 beside','`drops`: DROPS beside')
r=r.replace('## Unsure\n','## Unsure\n- The walkable data runs on across both ledges, though the heights say nobody can climb them. If players can walk up after all, the ledges stay as low steps but the red arrows would be wrong.\n')
open('out/report.md','w').write(r)
