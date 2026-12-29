import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('L908,1048 L921,1052','L908,1048 L912,1049 L921,1052')
r('L908,1064 L921,1060','L908,1064 L912,1063 L921,1060')
r('<path id="ledge-1"','<path id="wall-7" class="rm-s-wall" data-layer="walls" d="M912,1049 L911,1056 L912,1063"/>\n<path id="ledge-1"')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
i=[e['id'] for e in h].index('tube-east')
h[i]={"applies_to":{"box":[876,1044,990,1068]},"for":["decorator","reviewer"],"id":"tube-closed","meant":True,
"text":"Both halves of the tube are closed on purpose, the west one by wall-7 at x 912, the east one by wall-6 at x 948: nobody gets into either from the middle. Tried in the game, see the remark tube-west-closed. No one-way arrow at either. The floor inside both stays drawn. The gap between them, x 921 to 936, is open and joins the north and south halves of the chamber."}
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Altar Room, 152/0, round r0

No findings this round. One remark, done:

- **tube-west-closed**: the west half of the tube is closed by a new line, wall-7, across it at x 912. It ends on the drawn sides of the tube, y 1049 and y 1063, a little past the y 1050 and 1061 of the remark, so that no gap stays. The gap in the middle of the chamber stays open. The handoff entry tube-east is replaced by tube-closed, which covers both halves.

The rest of the drawing is that of the last run, unchanged:

- Drawn: both tunnels, the chamber between them (blank on the game map), the tube across it, and a short way past each exit. All lines and floor are natural.
- A ledge crosses the north tunnel at y 871.
- Left out: the loop round the crystals (a landmark), the banners and small rocks, and the tunnels beyond where the game map ends them.

Unsure of:

- Whether the north step really cannot be climbed. This is read from the data, not tried in the game.
- Whether the lines of the two closed tube halves should be paler, as F-03 has it for a part nobody reaches. They are kept at full strength: the tube's sides are also the walls of the chamber that people walk along.
- The markers zone_1 and zone_2 lie past the drawn floor.
''')
