import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-arrows-shelf-ledges':
        e['text']="The 16 shelf ledges of F001 and F003 (ledge-1 to ledge-16) have no one-way arrow, on purpose. By the cartographer's notes, the other 14 shelves are open at an end, where the front turns into a slope or narrows towards the wall round a tunnel corner, so I take it that people get up there as well as down; neither of us tried it in the game, and I did not measure the slopes. The two closed ones (shelf-closed-ne, shelf-closed-sw) can only be dropped off, and no known way leads up to them. ledge-17 in the tunnel at G-7 is another case: it lies across the way people walk, and has its arrow (tunnel-drop-g7)."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
t=t.replace('# Decorator, 205/3\n','''# Decorator, 205/3

## This run, round r1

- The cartographer added a second free-standing rock, wall-18 near (1047, 828), and made ten of the shelf ledges longer (F002, F003). None of it touches the arrow of tunnel-drop-g7, and I changed no decor and no labels.
- The rock stays a plain outline with nothing added, like the larger one beside it.
- I looked at the new preview of the whole cave beside the game map, and at the arrow close up.
- In the handoff I put the note on the shelf ledges in line with the cartographer's new one.

Unsure of: whether people can walk up onto the shelves. The ledges leave shorter open ends now, and I did not measure the slopes there. If they cannot, the shelves are drops that nobody is known to get onto, so I would still draw no arrows.
''',1).replace("made ten of the","made nine of the")
open(p,'w').write(t)
