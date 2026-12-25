p='out/drawing.svg'; s=open(p).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('M1152,1306 L1174,1306 L1174,1318 L1152,1318 Z','M1142,1306 L1174,1306 L1174,1318 L1142,1318 Z',1)
r('L1130,1306 L1152,1306','L1130,1306 L1142,1306',2)
r('L1152,1318 L1130,1318','L1142,1318 L1130,1318',1)
r('M1152,1318 L1130,1318','M1142,1318 L1130,1318',1)
open(p,'w').write(s)
import json
E=lambda i,f,t,b,**k: dict(id=i,**({'for':f} if f else {}),text=t,applies_to={'box':b},**k)
D='decorator'; R='reviewer'
h=[
E('three-floors-drawn',[D,R],'New against the original (row 1): three floors lie over each other here. The trap room at -0.3 yalm is the upper floor, drawn solid (its east end is on floor-L1). The dashed line at x 1172 is the west wall of the pit at -24 yalm; the pit\'s other walls lie within 2 to 6 px of the room\'s own walls, so they have no line of their own. The dashed lines at x 1178 and 1190 and y 1056 are the north end of the tunnel at -40 yalm. The brief\'s pieces P4 and P6 are this room, not a bridge.',[1166,1036,1200,1076],meant=True),
E('ways-down',[D,R],'The ways down are trap door _2ra in the room (1184, 1046) and lid _2rd in the pit\'s floor (1184, 1064). Both are plain floor (R-07). That people fall one way only is read from the objects, not seen in play.',[1178,1040,1192,1070]),
E('tunnel',[D,R],'The tunnel is not on the game map, but players reach it. It climbs from -40 yalm in the north to -16 in the south and leaves for map 99/5 at (1184, 1344). The texture shows six flights of stairs across it, at about y 1104-1116, 1130-1142, 1168-1180, 1194-1206, 1232-1244 and 1258-1270. They are left as plain floor for the decorator.',[1176,1069,1192,1376]),
E('gate',[D,R],'New gate with door _2r4: a wall across the corridor with a 13 px opening. The game map does not show it.',[820,1041,828,1071]),
E('trap-room-door',[R],'The way into the trap room narrows to the 8 px of door _2r0. The jambs are in this map\'s traced lines.',[1176,1036,1192,1046]),
E('hall-pillars-gone',[D,R],'The original has pillars at (976, 1010), (944, 1018), (1036, 1030) and (958, 1098) and two bumps on the west wall at (922, 1043) and (922, 1069). Here the pictures show plain floor at all six, so they are taken out. That they are the gone objects of rows 2, 3 and 10 is judged from their places. The rocks at (960, 1056) and (1003, 1055) still stand.',[905,1000,1045,1105]),
E('hall-rocks',[R],'The insides of the two rocks in the hall are islands on purpose.',[950,1045,1012,1066],meant=True),
E('props-not-drawn',[D],'New braziers, torches and banners in the hall and west corridors (rows 2 and 5 to 9) are too small for lines. Row 4, the top of the small round room, changes nothing on the floor.',[804,960,1072,1140]),
E('hall-stairs-to-map-2',[R],'The brief lists seven stairs to 99/2 inside the hall. The pictures show plain floor there and the game map draws none, so nothing is drawn. Not confirmed.',[952,992,980,1124]),
E('passages-run-on',[D,R],'The original drew no way past its passages. Each now runs on and fades (E-02, E-03).',[864,856,1312,1376]),
E('passage-by-tunnel',[R],'This passage to 99/5 stops at x 1174, short of the tunnel, which lies 16 yalm lower: run on further, the two would look joined. To give it 32 px to fade in, its solid walls end at x 1142, 10 px before the data does.',[1130,1304,1176,1320]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 99/1, round r0

No remarks and no findings were open.

## Changed against the original

- **Trap room, pit and tunnel (row 1, I-8 to I-11).** The tunnel is new, from under the trap room south to the passage to 99/5 at (1184, 1344). Under the room, the tunnel's end and the pit's west wall are dashed. The pit's other walls almost coincide with the room's and have no line. The way into the room narrows to its door, _2r0.
- **Great hall (rows 2, 3, 10).** Four pillars and two bumps on the west wall are gone in this time. The two rocks in the middle stay.
- **Gate (row 5, F-8).** A new wall across the entrance corridor, open 13 px at door _2r4.
- **Passages.** All four passages at the map's edges now run on and fade; the original had them cut off square. The south-east one is kept short of the tunnel, and its solid walls end 10 px earlier.

## Left as it was, on purpose

- Rows 4 and 6 to 9: a tower top, torches, banners and small wall pieces. They change no floor.
- The seven stairs to 99/2 that the brief lists inside the hall: the pictures show plain floor.
- Ten small posts and braziers that the drops check names in the hall: too small for lines.

## Unsure

- Whether the pit needs more than its one dashed line to be understood.
- Whether players fall from room to pit to tunnel, one way only. This is read from the trap door and the lid.
- What the seven stairs to 99/2 in the hall are.
''')
