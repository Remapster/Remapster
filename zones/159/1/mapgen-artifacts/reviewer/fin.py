import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The garden bank now has its ledge on both sides of the walkway, exactly where the remark has it, and the pond's edge ends on it. The rest of the map is complete and clean: all exits, the passage and all 12 doors are open, and the walls join. Two blemishes remain, both for compose: the new ledges end square and have no visible shadow."
d['remarks']={"cartographer:garden-bank-ledge":"followed: ledge-29 runs (723,1299), (736,1299), (741,1303), (742,1304), (742,1312) and ledge-30 mirrors it from (813,1299) to (794,1312). The pond's thin edge ends on them at (742,1304) and (794,1304), the small points at y 1305 are gone, and there is no line south of y 1312."}
d['new']=[
{"role":"compose","cell":"F-10/b3","box":[738,1299,798,1314],"ids":["ledge-29","ledge-30"],"severity":"low","category":"design",
 "title":"The two garden ledges end square",
 "text":"ledge-29 at (742,1312) and ledge-30 at (794,1312) end in the open at full width, cut off square. A slope leads down beside these ends, and the W-05 picture of a gap with a slope shows both ledge ends running to a point; W-10 asks the same of a line that ends in the open. The drawing is right: both are plain lines that end where the remark has them. Right: compose narrows the last stretch of both. If compose takes the walkway between them for an opening in a built wall, that is the cause to look at."},
{"role":"compose","cell":"F-10/b3","box":[742,1299,794,1312],"ids":["ledge-29","ledge-30"],"severity":"low","category":"missing",
 "title":"No shadow shows at the foot of the two garden ledges",
 "text":"The walkway lies about 1.2 yalm below the bank (-1.5 against -0.3), and H-06 gives every drop a soft shadow on the lower ground, half strength at this height. Beside ledge-29 and ledge-30 the floor has the plain colour #f1daa4. The shadow mask in map.svg (rm-drops) is only 1 to 2 of 255 there, against 47 at the foot of ledge-1 in E-11, a drop of 1.9 yalm. Right: a faint shadow on the walkway side of both ledges, from y 1304 to 1312."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of 159/1, regeneration ticket #1811

All 31 cells looked at. The remark garden-bank-ledge is carried out on both sides of the walkway in F-10, and the pond's edge follows. Two new low findings, both for compose: the new ledges end square, and they have no visible shadow. Nothing for the cartographer or the decorator.

## Routes

- North-west exit (F-5) to the octagon (F-8/G-8) and the square room in F-7: by F-6, G-6, G-7. Clear.
- North-west exit to the square hall (F-11): by G-7, H-7, H-8, H-9, H-10, H-11, G-11. Clear; the six side chambers on the way read as rooms with a door.
- Northern exit (I-6) to the H corridor: by I-7, J-7, J-8, I-8, I-9, H-9. Clear.
- North-east exit (J-3) to the J-7 crossing: by K-3, K-4, K-5, K-6, J-6. Clear; the door in J-7 reads as a narrow opening.
- Square hall (F-11) to the garden's island (F-9): by the door at (768,1350) and F-10. Clear; the two ledges leave the way open between them. Raised: their square ends and the missing shadow.
- Passage from 159/2 (D-11) to the square hall: by E-11, down the drop with its red arrow. Clear.

## Unsure

- **Step south of the ledges.** The remark wants the slope south of y 1312 without a line, and the map has none. It is not smooth all over, as the cartographer's handoff says: in its middle, at y 1324 from about x 754 to 781, the height map has a sharp step of up to 1.3 yalm, and the 3D view shows its stone face, straight ahead of the door. At x 742 to 752 there is another at y 1312, 1.0 yalm falling to 0.6. People can walk round by the slopes at the sides. By W-05 the middle step might want a line. Not raised, as the remark ranks first; Bev or an editor may want to look.
- **Ledge ends.** W-10 also says that ends at an opening stay wide. I went by the W-05 picture of a slope in a gap, where they run to a point.
- **159/3.** The remark says the garden there has the same ledge. My data shows this map only, so I did not compare them.
- **West passage.** The one-way drop is judged by its height (1.9 yalm) and was not tested in the game.
- **Exits.** The data has more floor past the three zone lines. The roles left it out because the zone line fills the corridor; nothing in my data proves that nobody walks there.
- **Height tone.** The upper corridors lie 8 yalm above the main floor in the same tone. H-01 lets a map with little height keep its colour; not raised.
- **Exit names.** The game map prints Yhoator Jungle once for two exits; here each of the three has its own, by E-05.
""")
