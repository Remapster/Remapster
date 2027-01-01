import json
p='out/handoff.json'; h=json.load(open(p))
d={e['id']:e for e in h}
g=d['gate-jambs']; g['id']='gate-piers'
g['text']=("The two gates, at x 934 and x 1114, are about 4.5 yalm wide in a corridor of about 7. Their piers are drawn under the gallery: each dashed corridor side "
"(wall-t813b1.3, wall-t813b1.4, wall-t7e3e3.2, wall-t7e3e3.3) runs from the arena's wall to the gate and turns 4 px in there, so the way is 14 px wide, y 1017 to 1031. "
"The 6 px from each corner to the gallery's outer edge have no line on purpose: about 3 px of it show, as wide as the other gaps of the dashes. A piece of its own there "
"comes out of compose thinner and paler. The ticket names only the east gate, _jz4; the west one measures the same and is drawn the same.")
d['gallery-over-corridors']['text']=d['gallery-over-corridors']['text'].replace("the corridor sides are dashed under it.","the corridor sides are dashed under it, up to the gates.")
d['west-exit']['text']=("The west end is open: the exit to Aht Urhgan Whitegate, as the game map names it. The way past it runs from x 856 to 816 and fades out. "
"The preview of this round draws its sides solid: compose finds nothing over the way. F004 was closed with dashed sides, as a double door stands at x 856. "
"Nothing was changed here; if the dashes are wanted, data-covered=\"yes\" on floor-4 brings them back. The arrow of the label can start west of x 816.")
s=d['stands']
s['text']+=(" Still open for the decorator, F008 and remark ticket-2026-12-31: the sides of the stands show as light dots on the wall wall-ta79d1. That wall is unchanged, 3 px wide, "
"so its inner edge is at y 948.5 in the north and y 1099.5 in the south; the sides should end there, their round ends counted in.")
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write('''# The Colosseum, 71/1: cartographer, r0 of the ticket of 2026-12-31

## The remark ticket-2026-12-31
- **The gate _jz4, done.** Its two piers are back, as a small corner on each side on `walls-hidden`, dashed under the gallery. The way through is 14 px wide, y 1017 to 1031; it was 22.
- **The west gate, done too.** The remark does not name it, but it measures the same (x 934, the same 14 px), and a doorway has its true width. Both gates now look alike.
- **The stands (F008), not mine.** The sides of the stands are the decorator's lines. The arena's wall is unchanged, and the handoff gives its inner edges: y 948.5 and y 1099.5.

## How the corners are drawn
Each corner is the end of the dashed corridor side, not a line of its own. Separate short pieces came out of compose thinner and paler, or darker where they overlapped. The last 6 px to the gallery's outer edge have no line; they read as one more gap of the dashes.

Nothing else in the drawing changed. Loose ends, reach, doors and drops: nothing to report, but the four separate places that the handoff calls meant.

## Left out on purpose
- The four fire stands and the six stands: the decorator draws them.

## Unsure
- **The corners against 71/2.** I cannot see 71/2 from here, so its wall-19 to wall-34 may be built differently. The reviewer could compare the two.
- **The sides past the west exit.** The preview draws them solid now; F004 was closed with dashed ones. I left it, as nothing lies over the way in 3D.
- **The east end** stays closed, as the models have it. The game map leaves it open without a label.
- **The gallery's lines** keep their full strength, though nobody can reach it: the inner one is also the arena's wall.
''')
