import re,json
p='out/drawing.svg';t=open(p).read()
n=iter(range(7,99))
t=re.sub(r'id="fade-[\w-]+"',lambda m:'id="floor-%d"'%next(n),t)
open(p,'w').write(t)
B={"box":[826,826,1222,1222]}
R="corridors-fade-behind-portals"
three=" By remark "+R+" the three groups of rooms are not joined on this map; each is reached through its own portals."
h=[
 {"id":"ends-at-portals","for":["decorator","reviewer"],"applies_to":B,"text":"By remark "+R+", each of the nine corridors ends at its coloured portal: floor and side walls stop there, and a context piece 48 px long behind it fades out. The portal lines, from side wall to side wall: y 928, x 979 to 1005; x 1136, y 851 to 877 and y 915 to 941; y 912, x 851 to 877 and x 915 to 941; x 928, y 1043 to 1069; x 1120, y 979 to 1005; y 1136, x 1107 to 1133 and x 1171 to 1197. The mouths have no wall line across. The coloured waves of L-06 that belong there are the decorator's."},
 {"id":"left-off-behind-portals","for":["decorator","reviewer"],"applies_to":{"box":[826,826,1222,1396]},"text":"Left off on purpose, by remark "+R+", although the game's map draws them: the round hall, the south square room, the southwest double room with the corridor to Beaucedine Glacier, and the outer bends of the three loops. Labels, arrows, landmarks or decorations that stood on them have no floor under them now; the way to the glacier, its name and its arrow no longer belong on this map. The groups round-hall and southwest-wing are gone from the drawing."},
 {"id":"north-group-apart","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[960,832,1190,982]},"text":"The north rooms stand alone."+three},
 {"id":"east-group-apart","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1066,960,1216,1190]},"text":"The east rooms stand alone."+three},
 {"id":"west-group-apart","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[832,858,982,1088]},"text":"The west rooms stand alone."+three},
 {"id":"doorways-measured","for":["decorator","reviewer"],"applies_to":B,"text":"By remark narrow-doorways, the nine doorways between corridors and rooms are drawn at their measured width of 10 px, with a short wall on each side, although the game's map draws them open at full width. R-06 of the dungeon page asks for the same."},
 {"id":"nothing-to-fill","for":["decorator","reviewer"],"applies_to":B,"text":"There is no hole, pit, drop, water or stairway on this map, so nothing is marked as one. The low steps in the rooms are about 0.3 yalm and have no line (W-05, H-04)."},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
