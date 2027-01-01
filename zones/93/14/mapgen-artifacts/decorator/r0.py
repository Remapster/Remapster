import json,re
p='out/decor.svg'; s=open(p).read()
for i in ('lift-north','lift-south'):
    a=f'id="{i}" data-layer="decorations" class="rm-s-decoration"'
    assert a in s
    s=s.replace(a,f'id="{i}" data-layer="landmarks" class="rm-s-building"')
for i in ('shed','shelter'):
    s,n=re.subn(rf'<path id="{i}" [^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='scenery-not-on-game-map':
        e['applies_to']['box']=[1062,949,1111,1027]
        e['text']="The game map draws only the cave outline. The two lift platforms come from the texture map and the 3D view, and are drawn as landmarks in the building line, as ticket-2026-12-31 asks, to match the same lifts on the zone's other maps. They have no paper fill, because their decks are floor. The closed shed at (1083, 941) and the open shelter at (1032, 1041) are left out on purpose, as the same ticket asks. Boulders, carts, broken timber, lamp posts and tunnel props are left out as too small."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
