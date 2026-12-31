import json
def e(i,f,t,b,**k): return dict(id=i,**({"for":f} if f else {}),text=t,applies_to={"box":b},**k)
D,V,E="decorator","reviewer","editor"
json.dump([
e("hollow-pit",[D,V,E],"The hollow under the ring and bridges (-0.5 at its terrace, -6.5 at its bottom, lit hexagons in the middle) is drawn as three pits, although the brief lists its terrace as floor nobody walks. No floor leads on from it, and an unseen wall along the arena's north edge keeps people out. The gap between each ring end and the side platform belongs to it. The game shows pale stone there, not black: editor, is brown right?",[832,650,1216,942]),
e("bridge-drop",[D,V],"The two side bridges end 4 yalms over the arena's north corners. By the data people can drop from the bridge's south edge to the arena and not climb back: each edge (ledge-taef01, ledge-t8831d) needs a one-way arrow, down to the south. The arena's edge runs on dashed under the bridges.",[861,862,1187,920]),
e("gallery-reach",[V,E],"No stairs or ramp join the arena to the gallery, and the data has no exit or starting point. The gallery is drawn at full strength, as the data counts it as reached. If players start in the south and never get up there, it should have pale lines (F-03).",[701,400,1347,926]),
e("one-island",None,"The map has no exit, so the whole floor is one closed piece. The ends of the four corridors are closed with a wall line (E-01, T-06), though the game shows black there.",[701,400,1347,1652],meant=True),
e("ring-niches",[D,V,E],"The two niches in the ring's outer wall are arches with a shut door leaf. The data has no door there, so the wall runs along the leaf (E-01).",[826,714,1222,746]),
e("rim-trench",[V],"Left out on purpose: the narrow trench (-4.5) between the arena's edge and the rock, and the dark pits beside the south ramp (-7). Nobody gets there; the arena's edge is the one line. The bare strips on both sides of the ramp are its raised stone sides, not floor.",[826,943,1222,1250]),
e("ramp",[D],"A smooth ramp without steps leads from the arena (-2.5) up to the south door (0). No stairs seen on the map. The bridges slope too. The platform has a round hexagon pattern and the arena floor an engraved sign near 1024,990.",[1002,1106,1046,1256]),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Stellar Fulcrum, 179/101, round r0

There were no remarks or findings. The map has no game map, so shapes come from the texture and height maps and the 3D views. East and west are mirrored, as in the data.

## Drawn
- The gallery: north corridor, ring, three bridges, middle platform, side platforms and side corridors.
- The arena below it, with its edge dashed under the two side bridges, the south ramp, the open door and the south corridor.
- The hollow under the gallery as three pits.
- All floor and walls as built: the ground is smooth worked stone.

## Moved or left out on purpose
- The ribs in the corridors, about half a yalm deep, and the small pillars at the ring's north mouth. The walls run straight.
- The trench round the arena, the pits beside the ramp, and the posts under the bridges.
- The rock lines across the south door: the way is open there.
- The four corridor ends are closed, as the data has no exit there.

## Unsure
- Whether the hollow should be brown: the game shows pale stone with lit hexagons at its bottom.
- Whether players ever get onto the gallery. If not, its lines should be pale.
- Whether the shut leaves in the ring's two niches ever open.
""")
