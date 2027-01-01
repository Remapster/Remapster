import json
H=[
("no-labels",["reviewer"],"labels.json is empty on purpose. This map has no game map, no exits and no named place in the brief or the features; the way to the Ground Floor is a passage, and passages get no label (E-04).",{"box":[560,710,1540,1690]}),
("passage-mark",["reviewer","cartographer"],"The cartographer asked for an arrow or link at the top of the stairs. E-04 gives passages no label and links are made by mapgen, so I drew none. The treads run right up to the cut at K-10.",{"box":[1370,1190,1490,1260]}),
("stair-lines",["reviewer"],"The real steps are 2.25 degrees of the ring wide, about 16 px. The lines stand at a third of that, about 5 px apart, to keep the 4 to 6 px of F-08. So there are three lines per real step, 312 in all. One line per step gave uneven stairs in the preview, as compose adds half steps to some of the gaps and not to others. The points have one decimal, not whole px, so that the spacing stays even.",{"box":[563,840,1486,1690]}),
("root-overhead",["reviewer","cartographer"],"The thin brown lines between the two feet at J-9 are the fork and trunk of the root, high over the hall. People walk under it, so it has no fill and closes no way. Feet and floor are from the data; the course of the fork overhead is an estimate from several 3D views, not a measured outline.",{"box":[1200,1070,1450,1230]}),
("crop-beds",["reviewer"],"Seven planters and three round beds hold vegetables in the 3D view, so they have the green of farms (M-04) on a paper rim. The rule names farms, not planters: a judgement.",{"box":[870,720,1500,1320]}),
("no-ponds-kept",["reviewer"],"No water is drawn. The three hollows with water in the brief are the inside of the root's east foot and of two closed mounds; I saw no water there in 3D either.",{"box":[660,1130,1450,1510]}),
("no-drop-arrows",["reviewer"],"No red arrow at the edge of the terrace's round step: the paved way in the same hall leads back up (E-09), and stops.geojson has no drop.",{"box":[915,965,1135,1075]})]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Heavens Tower, Basement (242/0): decorator, r0

There was no feedback and no finding. There is no game map for this map, so everything follows the texture map, the height map and the 3D views.

## Drawn

- The winding stairs, from the terrace in the north-west to the cut at K-10.
- The great forked root at J-9: its fork and trunk as thin lines over the hall. Three cut stones at its foot.
- One inner line in each of the six brick mounds, so that they read as domes.
- Nine trees, seven planters, three round vegetable beds, two crates in the hall and two chests on the terrace.

## Left out

- Labels: no source names a place here, and passages get no label.
- Water: the three hollows of the brief are insides of solid things.
- Red arrows: the paved way leads back up from the hall.
- Jars, ladders, stools and other things too small to read.

## Unsure

- The stair lines are three to a real step. The real steps are about 16 px wide, and the style guide asks for 4 to 6 px between lines.
- The course of the root overhead is estimated from 3D views, not measured.
- Green in planters: the style guide names farms, not planters.
- Trees that stand beside a crate are moved by a few px, so that they do not overlap.
''')
