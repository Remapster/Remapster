import json
A=["cartographer","reviewer"]
def b(*x): return {"box":list(x)}
h=[
{"id":"ruins-filled","for":["cartographer","decorator","reviewer"],"text":"The ruin trenches and the covered ruin ways of the original are gone in this map: sand slabs (de_fl_*) and sand-covered pieces (ga_co3, ga_up1) lie there, with only a few ruin tips and hollows a few yalms deep. The data has no floor under them. This holds for rows 1 to 6 and 10 of the brief's table. Take out the trench walls, the laid floor and the dashed covered ways there, and draw open sand."},
{"id":"exits-closed","for":["cartographer","decorator","reviewer"],"text":"At rows 7, 8, 9, 11 and 12 of the brief's table (H-4, M-8, L-5, K-7, H-10) the cave pieces de_tua_* of the original are gone and plain cliff pieces stand there. Close the wall and draw no cave behind it."},
{"id":"two-caves","for":A,"text":"The trim tunnels now shows only the two natural caves left. This one is a covered way from a mouth at (115, 358) round to a mouth at (114, 379), map units, under the desert. The trim desert shows the ground over it. The piece at (108, 370) lies past the edge of the desert ground, so it shows in both trims.","applies_to":b(106,356,116,379.5)},
{"id":"dead-end-cave","for":A,"text":"A short cave: its mouth is at the east, (195, 374), and its south end at (188, 379) is closed by rock in the data. The end past y 376 lies beyond the desert ground and shows in both trims.","applies_to":b(186.5,372,195.5,379.5)},
{"id":"buried-slab","for":A,"text":"The cover lists 30.6 square map units of floor no picture shows here. It is a flat sand slab (de_fl_2_m) at height 11 to 12 under two cliff pieces that are 13 to 24 high. I found no opening to it in the 3D views. Draw no floor or way for it.","applies_to":b(248,330,254.5,336)},
{"id":"buried-ground","for":A,"text":"The cover lists 24 square map units of floor no picture shows here. It is the low part of one desert piece (de_mobhi_jo3_m, down to -17) with another desert piece (de_mob_st1_m) lying over it. I found no cave mouth to it. Draw the upper ground only.","applies_to":b(144,240,152,248)},
{"id":"removed-shapes","for":["reviewer"],"text":"The trim desert removes nothing, so every shape the game map draws is in it. The trim tunnels leaves out the desert land and the filled ruins, which desert shows. Some small plants still stand as specks in tunnels: they are no walls."},
{"id":"straight-edges","for":A,"text":"Some traced lines of desert are straight and square, for instance near (179, 300), (116, 245) and (175, 385), map units. Judge them against the ground; several follow the edges of the terrain blocks and not a cliff."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 218/0, Abyssea - Altepa, r0

This map is an alternate of 125/0. The trims of the original no longer fitted: sand fills the ruin trenches and the covered ruin ways, so the lowest level is now the whole desert.

## Trims

- `desert`: the open desert as seen from above. Nothing is removed. Its target is now both levels, without the two caves. Visible: 99.9%.
- `tunnels`: the two natural caves that are left, from C-11 to D-12 and at F-12. The desert land and the filled ruins are dropped by name, and the caves' ceilings are cut 2 yalms over the floor. The three cuts over the old ruin ways are gone. Visible: 98.9%.

The cover passes: 99.9% of all floor people reach shows. The wall lines of both trims were previewed. Both caves have walls along their sides.

## Floor no picture shows

Two patches, both under solid desert ground. I found no way in, looking in 3D:

- (1003, 1334) px, H-10: a sand slab under two cliff pieces.
- (583, 978) px, E-8: the low part of a desert piece under another one.

I left them in the count and marked neither as `notfloor`.

## Remarks and findings

There were none.

## Unsure

- The data says people reach those two patches. The geometry shows no opening, but I judged that from pictures.
- The game map is faint and does not line up with the data, so I could not check the caves against it.
- I looked at some of the filled ruin places in 3D and at the rest only from above.
""")
