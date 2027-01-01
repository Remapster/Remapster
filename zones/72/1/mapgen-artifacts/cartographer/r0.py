import json
p='out/drawing.svg'; s=open(p).read()
a='<path id="wall-t9d5eb" class="rm-s-wall_built" data-layer="walls" '
assert s.count(a)==1
open(p,'w').write(s.replace(a,a+'data-unreached="1" '))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='south-ledge':
        e['text']=("The line along y 1116 and round the bay is a real drop of 4.5 yalms from the main hall to the south terrace. "
          "The game map does not draw it. An unseen wall stands along the whole of it, so nobody gets down (tried in the game on 2026-12-27): "
          "the terrace is an island nobody reaches. Draw no arrow here. The ledge keeps its full strength, as it is the edge of the hall.")
    if e['id']=='terrace-arcade':
        e['text']+=(" This outer wall (wall-t9d5eb) is pale on purpose, data-unreached, for ticket-2026-12-31 (F-03, Z-01).")
    if e['id']=='terrace-pillars':
        e['text']+=(" They keep full lines: ticket-2026-12-31 asks for pale lines on the outer walls of the terrace only.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
