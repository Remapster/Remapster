import re,json
p='out/drawing.svg'; s=open(p).read()
tok=dict(re.findall(r'^(\.rm-[\w-]+)(\{.*\})$',open('style/tokens.css').read(),re.M))
s=re.sub(r'^(\.rm-[\w-]+)\{.*\}$',lambda m:m[1]+tok[m[1]],s,flags=re.M)
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    e['text']=e['text'].replace('note north-rooms-only','remark north-rooms-only')
    if e['id']=='open-corridor-ends':
        e['text']="Three corridors end open on purpose, at the warps: south at (992, 928), east at (1136, 864) and east at (1136, 928). The style guide (E-02, E-03) asks for a short, faint way past a passage. It is left out here because remark north-rooms-only says to draw only up to the warps and that everything past them goes, and feedback ranks first. This is a reading, for the reviewer to check. If the faint way is wanted, the surveyor's entry way-past-the-warps has its measured sides, 32 px long each."
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Report, map 9/11, regeneration run, round 0

## Remarks answered

- north-rooms-only: still followed. The map holds the two north rooms and their three corridors, each up to its warp: south at (992, 928), east at (1136, 864) and (1136, 928). Nothing is drawn past a warp.

## Checked against the style guide of today

- Walls: all laid stone, so built and straight, 3 px. The shapes needed no change. The styles inside drawing.svg were old and now have the values of tokens.css.
- Floors: laid floor at one height. No ledge is needed.
- Holes and pits: the data shows none on this part of the map, so there is no mark.
- Rooms: people walk through both north rooms to get on, so they stay floor with walls (R-01, R-02). The three narrow doorways keep their true width (R-06).
- Exits: open at all three warps. The short, faint way past a passage (E-02, E-03) is not drawn, see below.
- Labels are the decorator's.

## Left out on purpose

- Pilasters along the corridors, as small bumps (W-07).
- The far end of the north-east loop, east of x 1136.

## Unsure

- The faint way past the three warps. The style guide asks for at least 32 px. Remark north-rooms-only says "up to the warps" and "Everything past it goes", and feedback ranks before the style guide, so I left it out. The remark is older than the rule and may mean only the hall and wings it names. If so, three pieces of floor in `context` add it; the surveyor measured their sides.
- The remark does not name the far end of the loop. Leaving it out is a reading of "up to the warps".
''')
