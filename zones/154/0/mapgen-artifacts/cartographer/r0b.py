p='out/drawing.svg'; s=open(p).read()
a="L864,871 L864,878 L873,882 L885,882 L895,893 L920,886 L936,882"
assert s.count(a)==2
s=s.replace(a,"L864,870 L865,877 L871,881 L880,883 L887,886 L893,890 L901,891 L912,889 L924,885 L936,882")
open(p,'w').write(s)
open('out/report.md','w').write("""# Dragon's Aery, 154/0: cartographer, round r0

There were no remarks and no findings. The regeneration ticket asks for today's style guide. I checked the last drawing against it and against the pictures, and changed only what differed.

## Changed
- **Exits (E-02, E-03):** the south way now goes on to y 1277, about as far as the game map draws it; it stopped at 1264. The walls of both ways go on solid and fade out. They were dashed before.
- **Pond shore (M-02):** the same line with softer bends, moved by a few px at most. The floor's edge moved with it.

## Checked and left as it was
- **Walls (W-01, W-07):** all natural. They follow the traced lines, simplified.
- **Floor (F-01):** all natural ground. compose adds the new colour and the darker edge.
- **Holes and pits (W-11, W-12):** there are none. The dark basin in the north chamber is the pond.
- **Labels:** they are the decorator's.

## Left out on purpose
- Four raised nooks in the tunnel walls, near (820, 1003), (1190, 615), (1130, 725) and (1242, 743). The wall runs along the foot of each.
- The rest of the cave beyond the two exits, and the openings high in the wall of the round chamber.
- `svgq.py finish` still says NOT OK for drops: 21 spots beside walked floor have no line. Most lie past the exits. The rest are rises of 1.1 to 1.5 yalm at low rocks along the walls.

## Unsure
- **Solid walls past the exits:** compose judged both ways covered, as rock lies over them. I set `data-covered="no"`, because that rock lies over the whole cave and the game map draws the south way openly. If the editors want dashes there, take the attribute off floor-2 and floor-5.
- **South hook, near (916, 1078):** the game map draws it, the data has no walkable floor there. I kept it.
- **Tunnel mouth, near (1268, 899):** the data flags it as water. I took it as dry floor, from the pictures and the game map.
- **Low rock along the east wall of the pond chamber:** it rises 1.1 to 1.5 yalm, over the 1 yalm of W-05. I drew no ledge, as it lies against the wall and the game map has none.

## A mistake to check
I ran `mg compose 154/0` once without `--preview`. It reported writing `./zones/154/0/map.svg`. That file is not in the sandbox, so it is most likely in the repository mg runs from. It was made from the drawing before this round's changes. I did not look at it or undo it, as it is outside my sandbox: please check it, and restore it or compose again.
""")
