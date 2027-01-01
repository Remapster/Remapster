import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('d="M929,961 L939,971 L964,971 L964,963 L1021,963 L1021,1012"','d="M964,971 L964,963 L1021,963 L1021,1012"')
r('d="M929,1087 L939,1077 L964,1077 L964,1085 L1021,1085 L1021,1036"','d="M964,1077 L964,1085 L1021,1085 L1021,1036"')
r('<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="M929,961 A','<path id="wall-1" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="M964,971 L939,971 L929,961 A')
r('0 0 0 929,1087"/>','0 0 0 929,1087 L939,1077 L964,1077"/>')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hall-ledge':
        e['text']="The game map does not draw this line, the data has it: the west part of the hall, the low curved terrace, lies 4.5 yalms below the east part. Nobody gets there: an unseen wall stands along the whole ledge and stops people both ways, and it was tried in the game (ticket-2026-12-31). So reach calls it an island, and that is meant. No red arrow (E-09) belongs here. The ledge keeps its full strength."
    if e['id']=='court-columns':
        e['text']="The two small closed outlines at 954, 996 and 954, 1052 are thick round columns (F003), no holes or pits. They keep full lines: ticket-2026-12-31 asks for pale lines on the outer walls of the terrace only."
h.insert(1,{"id":"pale-terrace","for":["decorator","reviewer"],"applies_to":{"box":[900,958,968,1090]},"text":"The outer walls of the low terrace, from 964, 971 round the arcade to 964, 1077, are pale on purpose (ticket-2026-12-31, F-03, Z-01). The ledge, the walls of the hall and the floor are not."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
