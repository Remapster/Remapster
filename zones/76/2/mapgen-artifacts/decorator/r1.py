import re,json
p='out/decor.svg'; s=open(p).read(); ids=[]
def f(m):
    g,x,y=m[1],int(m[2]),int(m[3]); ids.extend([f'platform-{g}',f'platform-{g}-disc'])
    return (f'<rect id="platform-{g}" class="rm-s-decoration" data-layer="decorations" x="{x-10}" y="{y-10}" width="20" height="20"/>\n'
            f'<circle id="platform-{g}-disc" class="rm-s-decoration" data-layer="decorations" cx="{x}" cy="{y}" r="6"/>')
s,n=re.subn(r'<circle id="teleporter-([\w-]+)"[^>]*cx="(\d+)" cy="(\d+)"[^>]*/>',f,s); assert n==5,n
open(p,'w').write(s)
json.dump([{"id":"F001","reply":"fixed","text":"Each of the five platforms is now a square of 20 by 20 px with a disc of radius 6 at its centre, both rm-s-decoration without fill, at the centres you give. The ids changed from teleporter-<room> to platform-<room> and platform-<room>-disc.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='teleporter-rings':
        e['id']='teleporter-platforms'
        e['text']="The square with a disc in each of five rooms is the raised platform there, drawn the same on all maps of this zone (F001). The game map does not draw it. It has no fill, as people walk on it."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("decorator, r0\n\nNo remarks and no findings were open.","decorator, r1\n\n- **F001**, fixed: the five platforms are now a square with a disc, as on the other maps of the zone. Nothing else changed in this round.")
r=r.replace("a thin ring for the round plate in five rooms. The game map does not draw these.","a square of 20 px with a disc of radius 6 in five rooms. The game map does not draw these.")
r=r.replace("- Whether the rings should stay, as they go beyond the game map.\n","")
open('out/report.md','w').write(r)
