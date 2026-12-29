import json
f='out/drawing.svg'; s=open(f).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('L1514,568 L1522,565 L1531,567 L1540,565"','L1514,568 L1522,565 L1533,564 L1540,568 L1544,580"',1)
r('d="M1540,565 L1544,580','d="M1544,580',1)
r('L1544,580 L1540,565 L1531,567 L1522,565','L1544,580 L1540,568 L1533,564 L1522,565',1)
r('L436,1761 L438,1769"','L436,1761 L441,1768 L454,1767"',1)
r('d="M438,1769 L454,1767','d="M454,1767',1)
r('M438,1769 L454,1767','M441,1768 L454,1767',1)
open(f,'w').write(s)
b=lambda *a:{"box":list(a)}
R=["decorator","reviewer"]
H=[
("gate-j4",R,"Row 1 and 18: the gate and its ground are gone. The way ends at the cliff foot at y 533-537. Nothing is drawn behind it; no exit name or arrow.",b(1228,520,1296,560)),
("gate-c14",R,"Row 2 and 17: the gate and its ground are gone. The way ends at the cliff foot at x 436. Nothing is drawn behind it; no exit name or arrow. The game map ends some 15 px further east; the line follows the data.",b(428,1744,476,1784)),
("gate-l4",R,"Row 3 and 19: the gate and its ground are gone. The way ends at the cliff foot at y 564-568. Nothing is drawn behind it; no exit name or arrow.",b(1500,552,1556,592)),
("guntower-gone",R,"Row 4: the guntower at I-8 is gone. Its outline is removed and the floor runs on. A landmark or label for it goes too.",b(1149,1061,1178,1078)),
("posts-gone",R,"Rows 6 to 13: the eight guard posts are gone, floor and walls removed. Bare ground lies there in the texture and all of it is walkable. Their boxes are in the brief's table. Any landmark, stairs or label the original has for them goes too.",None),
("e12-building-gone",R,"Row 5: the building at E-12 is gone. Its laid floor, walls and inner block are removed and natural floor runs on.",b(644,1560,670,1580)),
("g10-camp-gone",R,"Row 15: the building at the cliff of G-10 is gone. The natural wall now runs on behind where it stood (wall-964, joined to wall-2).",b(858,1268,888,1280)),
("no-change-rows",["reviewer"],"Rows 14 and 16 change nothing in the drawing: the object at B-8 lies west of the drawn floor, and the original draws no line for the barricades at J-6.",None),
("bones-left-out",R,"Low bone-like objects lie on the ground, such as round I-8 (1118-1190, 1012-1092). They are thin and people walk round them, so they have no line. The brief's table does not list them.",b(1115,1010,1192,1095)),
("west-end-kept",["reviewer"],"The west end of Skyrend is as in the approved original: closed at x 320, though the data has more ground west of it (surveyor's west-end). The east valley at J-9 is likewise as in the original.",b(320,992,368,1058)),
]
json.dump([dict(id=i,**{"for":a},text=t,**({"applies_to":x} if x else {})) for i,a,t,x in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Abyssea - Grauberg, map 254/0, round r0

There were no remarks and no findings. The drawing began as the finished drawing of 89/0; only the places in the brief's table changed.

## Changed

- **Three gone exits** (rows 1 to 3 and 17 to 19; J-4, C-14, L-4): the ways, gates and floor past them are removed. A natural wall closes each way at the foot of the cliff that now stands there.
- **Guntower** (row 4, I-8): outline removed, floor filled in.
- **Building at E-12** (row 5): laid floor, walls and inner block removed, floor filled in.
- **Eight guard posts** (rows 6 to 13): floor and walls removed; natural floor lies there.
- **Building at G-10** (row 15): removed; the cliff line runs on behind where it stood.

## Left as it was

- Row 14 (B-8): west of the drawn floor.
- Row 16 (J-6): the original draws no line for these barricades.
- The low bone-like objects on the ground: too small and thin for a line.
- Everything else, as in the approved original.

## Unsure

- C-14: the game map ends the way about 15 px further east than the data. The line follows the data.
- West end of Skyrend and the valley east of J-9: the data has more ground there, and it is not proven whether players reach it. Both stay as in the original.
- Only the listed places were compared closely with the texture; the rest was looked at in the preview of the whole map.
''')
