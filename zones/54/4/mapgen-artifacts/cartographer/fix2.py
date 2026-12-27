p='scratch/build.py';t=open(p).read()
for a,b in [('("wall-hid-1","1136,1056 1136,1074")','("wall-hid-1","1136,1056 1136,1063"),("wall-hid-1b","1136,1063 1136,1069"),("wall-hid-1c","1136,1069 1136,1074")'),('("wall-hid-4","1120,1136 1138,1136")','("wall-hid-4","1120,1136 1126,1136"),("wall-hid-4b","1126,1136 1132,1136"),("wall-hid-4c","1132,1136 1138,1136")')]:
    assert a in t; t=t.replace(a,b)
open(p,'w').write(t)
import json
B=["decorator","reviewer"]
H=[
("decks",B,"The four light platforms are wooden decks people walk on, about 4 yalm above the cave floor. Each has a ramp in one corner, left open at its head and foot: north and middle chamber going up east, south chamber going up away from the middle. A ramp has no steps, so no stairs are needed.",[1110,982,1148,1147]),
("cells",B,"Room 583: three small cells under the middle deck and three under the south deck. The front wall with its door openings is in interiors; the walls between and behind them are in walls-hidden, faint, because the deck lies over them. A full room outline came out as solid walls standing on the deck. The openings are drawn 3 to 4 px beside doors of 2.9 px, as whole px and line width allow no less.",[1118,1054,1140,1138]),
("sealed-stores",B,"The stores under the north chamber's deck and the south chamber's north deck are boarded up and have no door: nothing is drawn for them on purpose.",[1110,982,1148,1112]),
("middle-chamber",B,"The game map leaves out this chamber and the short way to it. It is real walked floor, so it is drawn.",[1092,1016,1148,1084]),
("gates",B,"Three gates of 5 yalm in ways about 8 yalm wide: the short straight walls on both sides are meant.",[964,982,1090,1130]),
("passages",B,"Four ways lead on to map 54/1 and are open here, although the game map closes them. The way beyond is a plain straight strip, not the true shape of map 54/1. The south one is longer so that marker map_l stands on it.",[924,919,1065,1197]),
("pillars",B,"The five closed outlines in the two west chambers are rock pillars, not holes or pits.",[978,976,1072,1132]),
]
json.dump([{"id":i,"for":f,"text":x,"applies_to":{"box":b}} for i,f,x,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Arrapago Reef, map 54/4, round r0

There were no findings and no feedback. This is the first drawing.

- **Cave**: natural walls along the edge of the floor in the `caves` trim, simplified. The gaps in the traced lines (east corners, two pillars, south wall) are closed by hand from the picture. Five rock pillars stand in the west chambers.
- **Passages**: all four ways to map 54/1 are open, with a short straight way beyond. The game map closes them.
- **Gates**: _1if, _1in and _1io have short straight walls on both sides.
- **Decks**: four wooden platforms on the upper level, with ledges at their free sides, open at the head and foot of each ramp.
- **Room 583**: six cells under two decks. Front walls with door openings are solid; the walls under the deck are faint.

Moved or left out on purpose:

- The middle east chamber is drawn, though the game map lacks it.
- The boarded stores under the other two decks, the crates, carts and barrels, and the two slivers of floor round the posts of the west gate are left out.
- At the gates the ways are up to 1 px wider than the floor, so that the gate walls show.

Unsure of:

- The cells are only 6 px wide. Their inner walls are drawn on `walls-hidden`, not as one room outline each, because compose drew that outline solid on top of the deck.
- Drops still reported beside walked floor are 1.0 to 1.9 yalm tall and up to about 2 yalm long. I took them for crates, carts and barrels from the pictures.
- `lint` names four gate walls of 3 px as stubs. They are meant.
""")
