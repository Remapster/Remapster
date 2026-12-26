import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('d="M776,588 L776,578 L736,578','d="M776,578 L736,578')
r('d="M776,588 L796,588','d="M776,578 L776,588 L796,588')
r('L973,1248 L1024,1248"','L973,1248 L1024,1248 L1024,1258"')
r('d="M1024,1248 L1024,1258 L1049,1258','d="M1024,1258 L1049,1258')
r('L1478,998 L1478,1085"','L1478,998 L1478,1126"')
r('L1376,1126 L1478,1126 L1478,1085"','L1376,1126 L1478,1126"')
open(p,'w').write(s)
R=["decorator","reviewer"]
def e(i,t,b,**k): return dict(id=i,**{"for":R},text=t,applies_to={"box":b},**k)
h=[
e("gone-exit-north","Gone exit, closed on purpose. The walkable floor ends about 3 yalm inside the gate arch, so the floor goes on to y 578 and a wall stands across it. The tunnel beyond is in the data, but nobody reaches it and the game map does not draw it: left out. No exit label or arrow here.",[730,537,782,592]),
e("gone-exit-south","Gone exit, closed on purpose. The walkable floor ends about 3 yalm inside the arch, so the floor goes on to y 1258 and a wall stands across it. The way beyond is left out, as on the game map. The game map draws a round tower on each side of the arch. No exit label or arrow here.",[990,1230,1086,1300]),
e("gone-exit-west","Gone exit, closed on purpose with a natural wall at the tunnel mouth, where the walkable floor ends. The game map closes this cave further east, near x 512; the drawing keeps the full walkable floor, as the original does. No exit label or arrow here.",[437,866,554,934]),
e("gone-exit-east","The three doors of the Mog Court are shut on this map: one straight wall, and no floor past it. The game map shows small bumps there, the door frames, too small to draw. No exit label or arrow here.",[1470,1030,1501,1095]),
e("interiors-gone","The other places of the brief's table (rows 1 to 14) change nothing in the drawing. What is gone are rooms and furniture inside buildings, which the drawing never showed, and the water behind the Mog Court. The new ground is at or behind street walls that stand where the drawing has them: the pictures show no new floor beyond them.",[976,672,1488,1232]),
e("sunken-street","The sunken Ore Street is reached by the stairs at its west end, under the walkways; its edges are drops, not mistakes. As on the original.",[966,700,1386,947]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 186/0 Dynamis - Bastok, r0

There were no remarks and no findings. The drawing is the original's; only the four gone exits are changed.

## Changed
- North (F-04): the way past the exit is gone from the drawing. The floor goes on about 3 yalm into the arch, as far as people can walk, and a wall closes it.
- South (H-10): the same.
- West (D-7): the tunnel floor is gone and a natural wall closes the mouth, where the walkable floor ends.
- East (L-8, Mog Court): the three doors are shut, so the east wall is one straight line.

## Left as it was, on purpose
- Rows 1 to 14 of the brief's table. The gone objects are rooms and furniture inside buildings that the drawing does not show, and water behind the Mog Court. I looked at the pictures of the street places, and in 3D at rows 1, 2, 3 and 7: the street walls stand where they are drawn. The other rows I judged from the pictures and the object names only.
- The loose ends, islands and drops the checks list, apart from the exits, come from the original.

## Unsure
- North and south: the game map draws a nearly straight wall across both arches. I followed the walkable floor, so each has a shallow nook.
- West: the game map closes the cave about 40 px further east. I kept the whole walkable floor.
- The brief lists the north and south tunnels as floor nobody walks. I left them out, because the exits are gone and the game map shows neither.
""")
