import json
A=["decorator","reviewer"]
def e(i,b,t,m=False):
    d={"id":i,"for":A,"text":t,"applies_to":{"box":b}}
    if m: d["meant"]=True
    return d
json.dump([
e("gallery-over-corridors",[814,926,1194,1122],"The ring round the arena is a gallery about 6 yalm up, a level above the arena, and it runs on over both corridors. Its two edges are therefore unbroken lines that cross the corridors, and the corridor sides are dashed under it. People walk from the corridors into the arena below it. The reach check counts the arena, the two corridors and the gallery as four separate places for that reason, and because the data lists no exit; none of them is a mistake. Nobody walks on the gallery.",True),
e("west-exit",[814,1009,858,1039],"The west end is open: the exit to Aht Urhgan Whitegate, as the game map names it. The way past it runs from x 856 to 816 and fades out; its sides are dashed because a double door stands over it. The arrow of the label can start west of x 816."),
e("east-end",[1118,1009,1196,1039],"The east corridor stays closed at x 1192: a shut double door stands there, and the game map, which leaves the end open, names no exit."),
e("gate-jambs",[930,1009,1118,1039],"The gates at x 934 and x 1114 are about 4.5 yalm wide in a corridor of about 7. Their jambs, about 1 yalm on each side, lie under the gallery and are left out: they only broke up the dashed lines. The door check therefore finds no line at door _jz4; the way is open there."),
e("stands",[963,943,1085,1105],"The six stands are the decorator's; the floorplan has only the arena's wall behind them, at y 947 and y 1101. The stone arches reach from x 965 to 993, 1010 to 1038 and 1055 to 1083. The counters reach to about y 955 in the north and y 1093 in the south; the awnings, which people walk under, reach further, as the game map's boxes do."),
e("fire-stands",[984,984,1064,1064],"The four dots of the game map are the feet of tall fire stands, about 6 px wide, at (992, 992), (1056, 992), (992, 1056) and (1056, 1056). They are not in the floorplan: the decorator draws them.")
],open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F004","reply":"fixed","text":"No wall crosses the west end any more. The floor goes on 40 px to the west in context, from x 856 to 816, and fades out. compose dashes its sides, since the double door lies over the way. The east end stays closed.","changed":["wall-t813b1.1","wall-t813b1.2","floor-4"]},
{"id":"F005","reply":"fixed","text":"You are right: in 3D it is a paved gallery that runs on over both corridors. It is now laid floor on level 1 all the way round. Both edges are unbroken squares, and the corridor sides are dashed under it, x 928 to 947 and 1101 to 1120. The short gate jambs at x 934 and 1114 now lie under the gallery and are left out, as they broke up the dashes. The halves wall-t2f29d and wall-tcde11 are part of wall-t4143d and wall-ta79d1 now.","changed":["floor-5","wall-t4143d","wall-ta79d1","wall-t2f29d","wall-tcde11","wall-t813b1.3","wall-t813b1.4","wall-t7e3e3.1","wall-t7e3e3.2","wall-t7e3e3.3","wall-1","wall-2","wall-3","wall-4"]},
{"id":"F006","reply":"fixed","text":"The six outlines are gone from the floorplan, and the arena's wall runs on unbroken behind them. The handoff gives the decorator the measures of the arches and counters.","changed":["wall-tdc2fd","wall-tff226","wall-tdb25d","wall-t4b433","wall-t50e9b","wall-ta114a"]}
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# The Colosseum, 71/1: cartographer, r1

No remarks this round. Three findings, all fixed.

- **F004, the west exit.** The west end of the corridor is open, and 40 px of floor go on past it and fade out. The sides there are dashed, because a double door lies over the way.
- **F005, the gallery.** The ring round the arena was drawn as the top of a wall. The 3D view shows a paved gallery about 6 yalm up that runs on over both corridors. It is now floor on the upper level, with two unbroken edges, and the corridor sides are dashed under it.
- **F006, the stands.** The six outlines are left to the decorator. The arena's wall runs on behind them.

## Left out on purpose
- The jambs of the two gates, about 1 yalm on each side: they lie under the gallery now and broke up the dashed lines.
- The four fire stands and the six stands: the decorator draws them.

## Unsure
- **The exit in the data.** The data still lists no exit at the west end. The opening follows the game map and F004; F001 asks the editors whether it counts as one.
- **The east end** stays closed, as the models have it. The game map leaves it open without a label.
- **The gallery's lines.** Nobody can reach the gallery, and the style guide draws such parts with lighter lines. They keep their full strength here, because the inner line is also the arena's wall and the game map draws both squares strongly. I could not see 71/2 to compare.
''')
