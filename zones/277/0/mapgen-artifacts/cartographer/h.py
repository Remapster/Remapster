import json
def e(i,fo,t,b,**k): return dict(id=i,**({'for':fo} if fo else {}),text=t,applies_to={'box':b},**k)
D,R,E='decorator','reviewer','editor'
h=[
e('lift-closed',[D,R,E],"The pointed platform in the west is, by its mesh name, a lift: the likely way to Ra'Kaznar Inner Court (276). It is drawn as a plain platform with a closed outline, as only the shaft lies round it, so nothing is open at the exit's position (446, 1027), which the brief calls set by hand and not exact. For the decorator: it wants the label Elevator and the exit's name; exits.json has no label for it. Its rim, about 1 yalm high, and its pedestals are plain floor without a line. svgq reach counts the map as an island because of this closed outline.",[449,952,634,1096],meant=True),
e('ponds-by-chamber',[D,R],"Two closed lines without a mark beside the platform and its footbridge, wall-t2dcdf in the north and wall-t3cb32 in the south: the floor data has deep water at -40.75 in them (W-12), though the pictures and the 3D view show a dry, dark hollow. Fill both as ponds, no brown. The edges on the far side follow the rock wall roughly.",[952,893,1153,1155]),
e('slabs-beside-hall',[D,R],"Two slabs about 1.8 yalms under the hall's floor. An unseen wall runs along the hall's edge, so nobody gets there: the wall is drawn full and the slabs have pale lines. No arrow.",[528,903,593,1145],meant=True),
e('floor-behind-chamber-wall',[D,R,E],"The chamber's west end is a carved wall with a door shape and red marks. The data has neither a door nor an exit there, so it is a closed line. The strip behind it is floor nobody reaches, in the brief's table, and has pale lines. Question for the editor: do people go through this wall to the zone's other map, the Audience Chamber (277/102)? The brief lists no way to that map. If so, the wall needs an opening here.",[884,986,922,1062],meant=True),
e('steps-seen',[D],"Low steps, left as plain floor: chevron steps on the east half of the chamber's platform, from about x 960 to 1040, and a chevron flight near x 925 to 960. The ring and the middle way are ramps without steps.",[925,973,1040,1075]),
e('ring-straight',[R],"The ring's walls have notches of about 1.1 yalms at each pillar and small cut corners. They are left out on purpose (W-07).",[761,741,1583,1307]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, cartographer, 277/0, r0

There were no remarks and no findings. There is no game map to compare with; shapes come from the texture and height maps, the traced lines and the 3D view.

## Drawn
- Entrance hall with the lift platform in the west, the ring of ramps with the middle way, and the chamber with its footbridge. All of it is laid floor with built walls.
- The way from the hall to the ramps (door _7p1) is open, as wide as the corridor: 54 px, about 8.4 yalms. The door's box is 10 yalms wide.
- The two hollows beside the footbridge are closed lines without a mark, as ponds.

## Moved or left out on purpose
- The ring's walls are straight: the notches at the pillars, about 1.1 yalms deep, are gone.
- Left out: the shell in the west, the lines under the platform and across the hall, and the sloping pillar bases on both sides of the chamber's west end. The brief lists these bases as floor; they rise about 3 yalms, so they are raised ground (F-05).
- The two slabs beside the hall and the strip behind the chamber's west wall are floor with pale lines, as nobody reaches them.

## Unsure
- Lift: its outline is closed. That it leads to Ra'Kaznar Inner Court is taken from its mesh name and the hand-set exit.
- Ponds: the data says deep water, the pictures show none. The far edges of both are simplified.
- The carved wall at the chamber's west end may be the way to the Audience Chamber (277/102). No data here says so; it is a question for the editor.
""")
