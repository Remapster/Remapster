import re,json
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<path id="plinth-[^>]*/>\n?','',s)
s=s.replace('data-layer="landmarks" class="rm-f-paper rm-s-building"','data-layer="landmarks" class="rm-s-decoration"')
ids=[]
def f(m):
    a,b,c,d=map(int,m[3].replace('L','').replace(',',' ').split())
    if a==c: b+=6; d-=6
    else: a+=6; c-=6
    ids.append(m[2]); return '%sM%d,%d L%d,%d"/>'%(m[1],a,b,c,d)
s=re.sub(r'(<path id="(stair-[\d.]+)"[^>]* d=")M([^"]*)"/>',f,s)
open(p,'w').write(s); print(n,len(ids))
json.dump([
{"id":"F002","reply":"fixed","text":"The four plinths are taken out; the hall is plain floor.","changed":["plinth-nw","plinth-ne","plinth-sw","plinth-se"]},
{"id":"F001","reply":"fixed","text":"The square of 20 by 20 px and the disc of radius 6 at its centre are both rm-s-decoration without a fill. Place and size are as before.","changed":["platform","platform-disc"]},
{"id":"F003","reply":"fixed","text":"All 60 lines of the twelve flights are 12 px long and centred in their corridors, at the same places along the climb.","changed":ids}],open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='plinths-drawn']
for e in h:
    if e['id']=='platform-not-pool':
        e['text']="The round blue-green shape at (1024, 960), called a pool or basin before, is drawn as a square platform with a round plate, in outline only and without water. The height map shows a flat top 1 yalm up, the plate level with its rim, and a short step up from the south, so people step on it. The game map does not draw it. teleporter_a stands beside it."
h.append({"id":"hall-plinths-columns","for":["reviewer"],"text":"The four low plinths of the central hall and the nine single columns are left out on purpose, as on the game map and in the same halls of the other maps.","applies_to":{"box":[992,1056,1056,1120]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, decorator, map 76/1, round r1

- **F002**, fixed: the four plinths are out.
- **F001**, fixed: the platform at (1024, 960) is in thin lines without a fill, as on 76/4.
- **F003**, fixed: the stair lines of all twelve flights are 12 px long, centred in the corridor.

The doorways of the floorplan changed; no decor touches them. There is no water and no label: the game map prints only the title, and there are no exits.

## Unsure

The platform was handed on as a pool. The heights show a flat top with a step up from the south, so it has no water colour.
""")
