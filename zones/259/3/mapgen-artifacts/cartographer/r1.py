import json,re
p='out/drawing.svg';s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
sub('<path id="floor-19" class="rm-f-floor_built" data-layer="context" d="M759,951 L759,915 L777,915 L777,951 Z"/>\n','')
sub('L752,968 L752,951"','L752,968 L752,952"')
sub('d="M784,951 L784,968','d="M784,952 L784,968')
nums=[int(x) for x in re.findall(r'id="(?:floor|wall)-(\d+)"',s)];n=max(nums+[52])
w=['M752,952 L712,952 L712,840 L824,840 L824,887','M824,905 L824,952 L784,952','M759,951 L759,929 L735,929 L735,863 L801,863 L801,887 L960,887 L960,905 L801,905 L801,929 L777,929 L777,951']
g='<g id="north-chamber" data-name="North Chamber">\n<path id="floor-19" class="rm-f-floor_built" data-layer="floor-L0" d="M759,951 L759,929 L735,929 L735,863 L801,863 L801,887 L960,887 L960,905 L801,905 L801,929 L777,929 L777,951 Z"/>\n'
ids=[]
for d in w:
    n+=1;ids.append(f'wall-{n}');g+=f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n'
s=s.replace('</svg>',g+'</g>\n</svg>');open(p,'w').write(s)
h=json.load(open('out/handoff.json'));h=[x for x in h if x['id']!='north-passage']
h.append({"id":"north-chamber-drawn","meant":True,"for":["decorator","reviewer"],"text":"The chamber north of the walk and its corridor are floor of this map now (F002), though the walkable data and the brief lack them and the brief still calls the door at (768, 953) a passage. The shapes come from the 3D view of the whole zone and the game map. The canal runs round the chamber, between its floor and the outer wall (712, 840) to (824, 952), and passes under the corridor from x 801 to 824; it joins the canal of the walk through the neck at y 952 to 968. Stairs go up east in the corridor from about x 928 to its end at x 960. No exit is listed there, and the game map closes the end with a line, so a wall stands there.","applies_to":{"box":[704,832,968,970]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The chamber, its corridor to x 960 and the outer canal wall are drawn at the edges you give; mg view of the whole zone and the game map agree with them. floor-19 is now floor of this map, no longer context, and the walk joins the south side of the chamber. The narrow neck at the doorway stays. The east end is closed at x 960 as on the game map: no exit is listed there. The stairs, from about x 928, are left to the decorator.","changed":["floor-19","wall-20","wall-21"]+ids}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r[r.index('## Drawn'):]
r=r.replace('- A short way past each of the seven passages. Its sides are dashed at the six great gates.','- The north chamber, its corridor and the canal round it (F002).\n- A short way past the six great gates, its sides dashed.')
r=r.replace('- The chamber and corridor the game map draws north of (768, 951): they are floor of map 259/0.\n','')
a=r.index('- The north chamber: Z-02');b=r.index('- The gates:')
r=r[:a]+'- The top of the stairs at (960, 896): closed by a wall, as on the game map. The 3D view shows only darkness there, and no exit is listed. If it is the way out of the zone, it should be open.\n'+r[b:]
r='''# Cartographer, map 259/3, round r1

## Findings
- F002, fixed: the north chamber and its corridor are drawn. In round r0 they were left out as floor of map 259/0; the finding shows that no map has them. Their edges come from the 3D view of the whole zone and the game map, as the walkable data lacks them.
- F001 is for compose, but its cause is gone: the canal no longer ends at y 951.

'''+r
open('out/report.md','w').write(r)
