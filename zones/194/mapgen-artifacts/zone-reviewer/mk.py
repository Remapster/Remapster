import json
new=[]
def f(m,cell,box,ids,sev,cat,title,text):
    new.append(dict(map=f"194/{m}",role="decorator",cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
S="It is the only name of a place on this game map. Map 194/14 has its name as a place label near the drawing (place.amaryllis-tower); do it the same way here: type place, between two horizontal grid lines, clear of every line. "
f(1,"H-6",[912,730,1139,870],[],"medium","missing","The name Amaryllis Tower is missing",
 "The game map prints ~Amaryllis Tower~ under the title, as on 194/5 and 194/14. Of these three maps of one tower only 194/14 has the name, so a player who comes from there through 194/5 cannot tell that this is the same tower. "+S+"There is room under the central hall, round (1024, 912).")
f(5,"H-8",[716,742,1206,1087],[],"medium","missing","The name Amaryllis Tower is missing",
 "The game map prints ~Amaryllis Tower~ under the title, as on 194/1 and 194/14. The passage in the west leads to 194/14, which has the name; this map, the largest part of the tower, has none. "+S+"There is room under the caves, round (980, 1140).")
f(2,"H-6",[842,652,1270,861],[],"medium","missing","The name Lilac Tower is missing",
 "The game map prints ~Lilac Tower~ under the title, and the finished map has it nowhere. The towers of this zone are told apart by these names, and 194/14 shows its own. "+S+"There is room above the middle chamber, between the two wings, round (1056, 740).")
f(3,"H-8",[979,912,1268,1200],[],"medium","missing","The name Marguerite Tower is missing",
 "The game map prints ~Marguerite Tower~ under the title, and the finished map has it nowhere. The towers of this zone are told apart by these names, and 194/14 shows its own. "+S+"There is room under the south chamber, round (1056, 1250).")
f(4,"I-8",[848,976,1396,1136],[],"medium","missing","The name Dahlia Tower is missing",
 "The game map prints ~Dahlia Tower~ under the title, and the finished map has it nowhere. The towers of this zone are told apart by these names, and 194/14 shows its own. "+S+"There is room under the large hall, round (1216, 1166).")
P="The raised platforms with a short flight of steps are the same object on 194/1, 194/2, 194/3 and 194/4: seen in 3D, each has two glass orbs at its front corners and one small device in the middle. 194/1 and 194/2 draw only the platform and its steps, 194/3 adds the device, 194/4 adds the orbs (Z-01: one drawing for one thing). "
f(3,"H-8",[979,912,1133,1200],["device-nw","device-ne","device-sw","device-se","device-north","device-south"],"low","design","The platforms have a circle that the other maps do not have",
 P+"The plain drawing of 194/1 and 194/2 is the clearest at this size, and the game map shows neither device nor orbs. Take out the six circles named here; the steps stay. Also in: H-7, H-9, I-8, I-9.")
f(4,"H-8",[985,981,1223,1131],["orb-nw-w","orb-nw-e","orb-ne-w","orb-ne-e","orb-sw-w","orb-sw-e","orb-se-w","orb-se-e","orb-north-w","orb-north-e","orb-south-w","orb-south-e"],"low","design","The platforms have pairs of circles that the other maps do not have",
 P+"The plain drawing of 194/1 and 194/2 is the clearest at this size, and the game map shows neither device nor orbs. Take out the twelve circles named here; the steps stay. Also in: I-8, I-9, J-8, J-9.")
D="The round chamber with the dome is the same on 194/2, 194/3, 194/4 and 194/5: the four 3D views from its door are alike, dome, pedestals and low ring step. "
f(5,"F-8",[716,972,756,1012],["tower-pedestals","tower-dome","stairs-tower-step"],"low","design","The dome is drawn otherwise than on the other three maps",
 D+"194/2, 194/3 and 194/4 draw it as two circles, one in the other. Here it is a small circle with six dark dots, which reads as a nut, inside a pale ring (Z-01: one drawing for one landmark). Draw it as on 194/3 (dome, r 8, and dome-top, r 3), centred on (736, 992), in place of the three shapes named here.")
f(2,"G-5",[859,655,869,663],["stairs-round"],"low","design","Two stair lines in the round chamber that the other maps do not have",
 D+"Only this map has two short stair lines north of the dome. The low step there runs round the whole chamber and is no flight that leads anywhere, and 194/3 and 194/4 leave it out (Z-01). Take out stairs-round.")
json.dump({"format":"remapster-review-delta/1","summary":"The two passages (194/1 to 194/5, 194/5 to 194/14) meet and are open from both sides, the exits have the right names, and no floor is on two maps beyond the strips. What does not fit is the names: the game map names the tower on all six maps, and only 194/14 shows its name. The platforms and the domed round chamber, the same in the game, are drawn in different ways from map to map.","new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, zone 194 (Outer Horutoto Ruins)

Looked at all six maps whole beside the game map, at both passages from both sides, and at the repeated objects in 3D.

**Fits:** both passages, the exit names and arrows, the floor (none on two maps beyond the strips), walls and stairs.

**Findings:** five medium (the tower's name is missing on 194/1, 2, 3, 4 and 5) and four low (platforms on 194/3 and 194/4, the dome on 194/5, two stair lines on 194/2).

## Unsure of

- **Tower names.** The game map prints them as a line under the title, and that place now holds "Map #1" and so on, which mapgen writes. I ask for place labels because 194/14 has one. If the editors would rather have the name under the title on every map, the label on 194/14 goes too, and the five findings are for `compose`.
- **Platforms.** Which drawing is right is a choice: orbs and device are both there in the game. I chose the plain one, as on 194/1 and 194/2, because the shapes are only 10 px wide. The steps also differ a little (two or three lines); I did not raise it.
- **Dome.** Two circles leave out the six pedestals round it. I went with what three of the four maps have.
- **Map number.** 194/14 is titled "Map #6". How maps are numbered is under discussion (E-04), so this is no finding.
""")
