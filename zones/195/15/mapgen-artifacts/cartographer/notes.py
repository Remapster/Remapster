import json
h=[]
def a(i,t,box,fo=("decorator","reviewer"),**k): h.append(dict(id=i,**{"for":list(fo)},text=t,applies_to={"box":box},**k))
for n,(x,y) in dict(north=(928,800),west=(736,992),east=(1120,992),south=(928,1184)).items():
    a(f"hall-{n}",f"The {n} large hall is sunken: floor at 28 yalm, a strip at 30 and niches at 32 round it, all behind one ledge line at the 28/30 edge. The two drops lie 2 to 3 px apart, so one line stands for both. The piers between the niches (about 5 px wide) are left out on purpose: the game map shows a plain square. reach calls the niches islands; that is meant. No red arrow: they are niches, not a way.",[x-46,y-46,x+46,y+46],meant=True)
    
a("hall-ramps","Where the corridors enter the four large halls the floor goes down 4 yalm, from 32 to 28, on stairs about 6 px long, between the ends of the corridor walls. Plain floor in the drawing. Twelve spots, three per hall.",[688,752,1168,1232],("decorator",))
for n,b in dict(north=[920,912,936,924],south=[920,1060,936,1072],west=[848,984,860,1000],east=[996,984,1008,1000]).items():
    a(f"broken-wall-{n}","Closed on purpose, as on the game map: a broken wall stands in this doorway. Its hole begins 3 yalm or more over the ring's floor and over 1 yalm above the other side, more than people climb. walkable.geojson joins the floor through it all the same.",b)
a("ledge-52","Ledge at 52 yalm over the hall floor at 48. The way from 195/17 comes in at 48, climbs stairs of 4 yalm (x 1280 to 1292) and ends on this ledge; from it people drop into the hall, 4 yalm, and cannot get back up. It wants stairs in the doorway and one red arrow across the ledge, pointing east. It is floor-L1, not a bridge, so there is nothing on walls-hidden.",[1280,1098,1304,1142])
a("exit-straight","The way past the exit is drawn straight south, as on the game map. In the data the corridor bends east from y 1230 on, past the zone line.",[1304,1216,1346,1256])
a("levers","The eight small doors of the game's list (_5fl to _5fs, 0.9 yalm wide) are not doorways: they stand free on the floor, in the side niches and beside the broken walls. No opening belongs to them. The four doors _5f1 to _5f4 are open gaps, 8 px wide, where the game map shows a closed line.",[840,904,1016,1080])
a("small-nooks","The four small chambers are plain rectangles (corner notches of 2 yalm left out), and the shallow pier in one side of each of the two eastern halls is left out. Bone beds, slabs and coffins are plain floor.",[840,860,1332,1140],("reviewer",))
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Cartographer, map 195/15, round r0

No remarks and no findings were open.

## What I drew
- The whole map as built walls on whole px. The layout repeats four times round (928,992), so I drew one quarter from the traced lines and pictures and turned it. Most lines therefore have new ids, though they run within about 1 px of the traced ones.
- Doorways at their true place, 8 px wide, narrower than the corridors.
- The four large halls: outer wall, and one ledge round the sunken floor.
- The ledge at 52 yalm in the east hall, on floor-L1, with its passage to 195/17. The exit to Batallia Downs is open.
- The main floor for the tone is set to 32 yalm, the height of nearly all corridors; mapgen had taken 45.55.

## Left out or changed on purpose
- The four broken walls close their doorways, as on the game map, though the walkable data joins the floor there.
- Piers between the hall niches, 2 yalm corner notches of the small chambers, two shallow piers in the eastern halls, bone beds, slabs and coffins.
- The floor data that sticks out behind walls, such as at (1248,918).
- The bend of the corridor past the exit.

## Unsure
- Broken walls: I judged by the height of the hole, 3 yalm over the ring's floor. Nobody has tried it in the game here.
- Hall niches: the steep stone slopes before the piers may let people climb from 28 to 32. I drew the ledge unbroken.
- Piers: they are 3.4 yalm wide and deep, over the size W-07 lets go. I followed the game map's plain square; they can be added.
''')
