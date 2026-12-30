import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='guild-link':
        e['id']='guild-houses-unreached'; e['applies_to']['box']=[536,1032,660,1138]
        e['text']="The two houses of the Culinarians' Guild and the small link between them have the pale lines of a part nobody reaches, as the remark guild-houses-unreached asks. The game map draws walkways from the deck to both houses; they are left out on purpose, as the zone has none. The link is only on the game map."
    elif e['id']=='river-name-place':
        e['id']='river-name-on-water'; e['applies_to']['box']=[1240,1265,1500,1820]
        e['text']="The name Blacktea River lies on the river at (1281, 1355), turned by 94 degrees, on one line, as the remark river-name-on-water asks. That goes before the place in water-names.json and answers F008."
    elif e['id']=='east-gate-closed':
        e['text']=e['text'].split(' wall-107 stands at x 1408')[0]+" The posts now stand at x 1408, in one line with wall-107 (F010). wall-107 is 3 px wide (rm-s-wall_built) and the posts 2.5 px (rm-s-building), so at zoom 12 the middle is wider by about 0.25 px on each side."
h.append({"id":"water-pond-colour","for":["reviewer"],"text":"All three waters, the river too, have the greener rm-f-pond on purpose: the remark pond-green-water asks for it and goes before S-03."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F010","reply":"fixed","text":"The two posts now run from (1408, 1102) to (1408, 1117) and from (1408, 1127) to (1408, 1141), and share their end points with wall-107. The sideways jog is gone; the towers are unchanged. At zoom 12 the middle piece is still wider by about 0.25 px on each side, as wall-107 is a wall of 3 px and the posts are landmark lines of 2.5 px. I left that, as the decorator uses no wall classes.","changed":["east-gate-posts"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
i=r.index('## Drawn')
new="""# Decorator, map 94/1, regeneration run, r0

Three remarks, all done as written:
- pond-green-water: the west lake, the north-east lake and the Blacktea River have the greener colour of ponds. Shapes and edges are unchanged.
- river-name-on-water: Blacktea River lies on the river at (1281, 1355), turned by 94 degrees, on one line. It keeps clear of both banks. This also answers F008.
- guild-houses-unreached: both houses of the Culinarians' Guild have paler lines, like the link between them. No walkway is drawn.

One finding:
- F010, fixed: the posts of the gate over the road east stand at x 1408, in one line with wall-107. The towers are unchanged.

All other shapes and labels are as they were.

"""
r=new+r[i:]
r=r.replace("Blacktea River stands where water-names.json puts it.","Blacktea River lies on the river.")
L=[l for l in r.split('\n') if not l.startswith('- Blacktea River: its name keeps')]
L=["- Gate over the road east: wall-107 is 3 px wide and the posts 2.5 px. Close up, the middle is wider by about 0.25 px on each side; at normal size it does not show." if l.startswith('- Gate over the road east: wall-107 stands') else l for l in L]
open('out/report.md','w').write('\n'.join(L))
