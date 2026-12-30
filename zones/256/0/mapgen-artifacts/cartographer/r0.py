import json
p='out/drawing.svg'; s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('M995 691 L995 490 L1011 490 L1011 474"','M995 691 L995 490 L1011 490 L1011 474 L1029 474"')
assert 'ledge-77' not in s
old='<path id="ledge-5" data-layer="walls" class="rm-s-wall_built" d="M740 1062 L798 1062"/>'
sub(old,old.replace('M740','M745')+'\n<path id="ledge-77" data-layer="walls" class="rm-s-wall_built" d="M742 1049 L759 1049"/>')
open(p,'w',encoding='utf-8').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='avenue-north-end':
        e['text']='The avenue ends at a double gate that never opens and is no exit, so a wall line closes it at y 474 (E-01, F012). The game map leaves a gap there; the line is meant. The data has paving beyond that nobody reaches.'
h.append({"id":"west-stairs-ledges","for":["decorator","reviewer"],"applies_to":{"box":[740,1045,800,1065]},"text":"The stairs climb east between two ledges: ledge-77 (y 1049), the edge of the arcade floor, new in this run, and ledge-5 (y 1062), the parapet on the street side, which now starts at x 745. Both are meant. The flight lies between them, about x 747 to 766, and must stay open at its west foot and its east top."})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F012","reply":"fixed","text":"You are right: the 3D view shows a shut double gate, and the walkable floor ends at y 474. wall-19 now goes on from 1011,474 to 1029,474 and joins wall-18 there, so the end is closed by one built line with plain corners. The handoff avenue-north-end says that the line is meant.","changed":["wall-19"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r+='''
# Run of 2026-12-30, r0

- F012, fixed: the avenue is closed at the gate that never opens, by a wall line from 1011,474 to 1029,474 (wall-19). The game map leaves a gap there; E-01 goes before it.
- Found on the way: the edge of the arcade floor on the west street had no line beside the stairs, though it drops up to 2.9 yalm (W-05). ledge-77 runs there now, from 742,1049 to 759,1049, where the drop is under half a yalm. The game map draws this edge too.
- ledge-5 starts at x 745, where its parapet starts, not at 740.
- The lines of stops.geojson that no wall follows were listed and compared with the heights. The rest lie in the gold halls, on ground nobody reaches or at crates.
- The two reasons of the ticket are for compose and the decorator. Nothing in the drawing had to change for them.

Unsure:
- South side of the west street, about 798,1114 to 804,1114: a step of 1.1 yalm, 2 yalm long, beside the stairs. Left without a line, as it is so short.
'''
open('out/report.md','w').write(r)
