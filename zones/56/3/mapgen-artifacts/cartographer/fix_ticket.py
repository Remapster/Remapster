p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
a='id="ledge-t8a7b4" class="rm-s-wall_built" data-layer="walls" data-unreached="1" '
assert s.count(a)==1
open(p,'w',encoding='utf-8',newline='').write(s.replace(a,a.replace('data-unreached="1" ','')))
p='out/handoff.json'; s=open(p,encoding='utf-8',newline='').read()
a='The deck at (1103,1253) has no steps, so its line is pale.'
assert s.count(a)==1
open(p,'w',encoding='utf-8',newline='').write(s.replace(a,'The deck at (1103,1253) has no steps, and that is no mistake. Its line has full strength like the others (ticket-2026-12-31): F-03 is for a whole part of a map that nobody reaches.'))
p='out/report.md'; s=open(p,encoding='utf-8',newline='').read()
s=s.replace('# Map 56/3 Periqia, round r1\n\n## Findings\n','''# Map 56/3 Periqia, regeneration run, round r0

## Feedback

- **ticket-2026-12-31** (done): data-unreached is off ledge-t8a7b4, the line of the deck without stairs at (1103,1253), so it is as strong as the lines of the decks beside it. This takes back what F003 of the last run asked for. The handoff entry store-decks says so too. Nothing else in the drawing changed.

## Findings of the last run
''',1)
a="- **F003** (fixed): data-unreached is on the deck's line. The floor and the room's own wall are unchanged."
assert s.count(a)==1 and 'ticket-2026-12-31' in s
s=s.replace(a,"- **F003** (fixed then, now overturned by ticket-2026-12-31): data-unreached was put on the deck's line.")
open(p,'w',encoding='utf-8',newline='').write(s)
