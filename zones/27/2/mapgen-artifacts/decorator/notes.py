import json
h=json.load(open('out/handoff.json'))
i=[e['id'] for e in h].index('no-water')
h[i:i+1]=[
{"for":["reviewer","cartographer"],"id":"ponds","text":"The ten hollows of the remark hollows-with-water are filled with the pond colour, rm-f-pond (S-03), up to the middle of their lines: pond-9, pond-20, pond-21, pond-29, pond-40, pond-41, pond-54, pond-55, pond-60 and pond-86, each with the number of its wall line. They have no edge of their own, because the wall line is the edge. The game map shows plain ground there; the floor data has deep water. This takes back the older entry no-water, which called them dry pits."},
{"for":["reviewer","cartographer"],"id":"sewer-channels-open","text":"The sewer channels, the low part of the crossing and the beds of the four sewer rooms have no water. The brief lists deep water there too, 1.1 yalm down, and the dry look in 3D is no proof against it. But the remark hollows-with-water names only the ten hollows, the game map shows plain ground, and the drawing has floor over the beds, which would hide a fill. Whether they should be water is a question for the editors. If yes, the cartographer has to take the floor out of the beds first, and 27/1 should be drawn alike."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 27/2, round r0

There were no findings and no remarks for the decorator. The cartographer's remark `hollows-with-water` changed the drawing: ten hollows are ponds now, no pits.

**Changed**
- The ten hollows are filled with the pond colour: D-7, F-7 (two), D-10, F-10 (two), J-7 (two), L-5 and the narrow one in the room at I-5. The wall line round each is its edge. The bridges between two ponds stay floor.
- The handoff no longer calls these hollows dry.

**Kept**
- The six red two-way arrows at the ladders between halls and tunnels, all stairs, and the ladder marks in the three narrow stubs.

**Left out**
- Labels: the game map prints only the title, and there are no exits to other zones.
- Arrows at the two places where people drop in from map 3 (H-7, J-9).

**Unsure**
- Whether the sewer channels should be water too. The data has deep water in them, 1.1 yalm down; the game map shows plain ground, and the remark does not name them. The floor lies over them, so the cartographer would have to open it first, here and on 27/1.
- Whether the editors want the three ladder marks: no rule or stencil covers them.
- Where the ladder at C-8 leads: its shaft goes up into black in 3D, and the data lists no passage.
''')
