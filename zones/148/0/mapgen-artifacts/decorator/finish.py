import json,re
p='out/decor.svg';s=open(p).read()
m=re.search(r'<use id="one-way-west"[^>]*/>\n',s).group(0)
s=s.replace(m,'');c=re.search(r'<circle id="idol" [^>]*/>\n',s).group(0);s=s.replace(c,c+m)
open(p,'w').write(s)
json.dump([
{"id":"F006","reply":"fixed","text":"Both arrows now have size 0.3 (L-06) and cross their ledges. one-way-south stands at (1183.8,877) and points straight down the tunnel, its head in the middle with about 1.5 px of floor on each side; the floor between the lines is only about 9.5 px wide, so 2 px do not fit. one-way-north stands at (1244.8,867.3), its head about 1.7 px clear of the hall's east wall and about 2 px clear of the corner to the west.","changed":["one-way-south","one-way-north"]},
{"id":"F007","reply":"fixed","text":"The brown arrow and the name at z440 are gone. The new one-way-west, size 0.3, stands at (1330,928), a little east of the exit where the tunnel is wider, and points west into the map, with about 1.3 px of floor on each side of its head. Beadeaux with one brown arrow now stands straight below the south tunnel, at the end of the road of z442. Its entry keeps the id exit.zone_line:z440: exits.json has one label for both exits under that id, and compose puts it back at z440 when the id is missing. The extra entry exit.zone_line:z442 with the empty text is gone.","changed":["one-way-west","exit.zone_line:z440","exit.zone_line:z442"]}
],open('out/replies.json','w'),indent=2)
open('out/report.md','a').write('''
# Regeneration ticket, 2026-12-31, r0

- **F006**, fixed: both red arrows are at size 0.3 and their heads stand in the middle of the floor, clear of the walls.
- **F007**, fixed: exit z440, where people only arrive, has no brown arrow and no name any more, but a small red arrow pointing into the map. "Beadeaux" with its brown arrow stands below the south tunnel, at exit z442. This also replaces the two arrows with one shared name from the first run.

Unsure:
- In the south and east tunnels about 1.5 px stay free beside the heads, not quite 2: the floor is about 9 px wide, the head 6.3 px, and 0.3 is the smallest size allowed.
- The label at z442 has the id of z440, because compose's list of exits has one label for both under that id. Without it compose draws a second "Beadeaux" at z440.
- Still not proven: that nobody can climb the two ledges at their sides.
''')
