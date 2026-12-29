import json,re
H=[]
def h(i,t,box=None,meant=False,who=("decorator","reviewer")):
    e={"id":i,"for":list(who),"text":t}
    if box: e["applies_to"]={"box":box}
    if meant: e["meant"]=True
    H.append(e)
ways=re.findall(r'^\| (264/\d) \| (?:floor|stairs) \| \((\d+), (\d+)\)',open('brief.md').read(),re.M)
for n,(m,x,y) in enumerate(ways,1):
    x,y=int(x),int(y)
    h(f"hilltop-way-{n}",f"The way to {m} listed here is a hilltop 5 to 11 yalm up that nobody can reach (surveyor: real-passages). No floor and no opening on purpose.",[x-3,y-3,x+3,y+3],True,("reviewer",))
h("two-passages","Only two passages are open: west to 264/3 at 861,944 and south to 264/8 at 1084,1168. Their sides are solid (data-covered no): in 3D only tree crowns lie over them. A slim root arch hung with vines stands right over the west door, at 858,944; it could be a landmark.",[820,930,870,960])
h("trunk-way","The two dashed lines are the inside of a hollow fallen trunk people walk through, north to south: a covered way (E-08), open at both ends. The trunk itself, about 1012 to 1028 px wide, is left to the decorator as a landmark, if it leaves the way readable.",[1008,964,1032,1000])
h("trees-in-the-wall","Five big trees stand at the edge of the ground, and the wall runs round their feet: 838,1012; 966,1012; 908,974; 998,927; 1068,1082. The bumps in the wall there are these trees; a tree on each would explain them.")
h("rocks-in-the-wall","The bumps at 891,1067, 908,1030 and 1219,1016 are high rocks that touch the bank, drawn as part of the wall.")
h("gate-7bz","Door _7bz fills the whole way between the banks. The way is open along its full width of about 13 px; the game's box for the door is wider than the way, so svgq doors reports the side walls.",[1106,1060,1126,1084])
h("left-out","Loose roots, small stones and plants on the floor, mostly in the big eastern clearing, have no line: they are small and people walk round them. Most of what the drops report lists is these, or the upper steps of the banks; the line is at the foot of the bank.")
h("game-map","The game map is one vignette of a wood, without ways, and fits the data nowhere. Shapes and places are from the data alone.")
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Yorcia Weald [U], map 264/5, round r0

There were no remarks and no findings.

## What I drew
- The brown ground between the banks as one natural floor, with the wall at the foot of the banks. The grass tops, which the data counts as floor, are left out.
- Two passages: west to 264/3 and south to 264/8. The other passages of the brief are hilltops and stay closed.
- The hollow trunk at 1020,982 as a covered way.
- The way to the big eastern clearing is open at door _7bz.

## Moved or left out on purpose
- Traced lines often ran along an upper step of a bank or across a tree or rock. I moved them to the foot and closed the gaps between them.
- Four short traced lines are dropped: wall-tc53c8, wall-t5f604, wall-t621c5, wall-tfa513. They lie up on the banks.
- Big trees and high rocks that touch a bank are part of the wall. Small roots, stones and plants on the floor have no line.
- Both passages have solid sides. compose dashed them at first, but only tree crowns lie over them, and a slim root arch at the west door.

## Unsure
- The game map gives no ways to compare with.
- The covered way fits a hollow trunk by the rule, but a drawn trunk with solid sides may read better.
- The foot of the bank is hidden by plants in places, at 1268,1092 and 1197,1125 above all; the wall there is a guess within a few px.
- How the two passages look on maps 264/3 and 264/8 could not be compared here.
''')
