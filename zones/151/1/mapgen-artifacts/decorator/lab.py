import json
p='out/labels.json';d=json.load(open(p));l=d['labels'][0]
l['label'].update(align='left',offset=[-497,-30])
l['arrow'].update(gap=102,length=72)
l['note']='gamemap: printed at (419, 1026), two lines, left-aligned; the arrow as printed, from just past the faded end of the drawn road'
json.dump(d,open(p,'w'),indent=2)
json.dump([
{"id":"statues","for":["reviewer"],"text":"The game's map draws neither statue. Both are added as small landmarks (a ringed dot): one on the rock platform just inside the middle west arch, one in the round room south of the hall. People walk round them. The platform itself has no outline, since a line there would read as a wall across the way in.","applies_to":{"box":[908,1036,1074,1138]}},
{"id":"ways-on-unnamed","for":["reviewer"],"text":"The three corridors that end open, at (896,864), (1280,992) and (1152,1312), have no label: the game's map prints none, and no file here says which map of the castle each leads to.","applies_to":{"box":[880,840,1300,1330]}},
{"id":"exit-arrow","for":["reviewer"],"text":"The exit arrow lies level at y 1056, as on the game's map, though the drawn road bends south as it fades at about x 672.","applies_to":{"box":[580,1030,770,1092]}}
],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Castle Oztroja, map 151/1, round 1

No notes and no findings came with this round.

- Water: none in the data and none on the game's map.
- Landmarks: the game's map draws none. Added the two statues the brief names, at (930, 1056) and (1056, 1124), as small ringed dots.
- Labels: the exit to Meriphataud Mountains, the only name the game's map prints beside the title. It stands where it is printed, left-aligned, with the printed arrow.
- Left out: the thin fire stands and lamps, and the hall's patches of grass. They are small and block nothing much, and the game's map has none.

Unsure of:
- The three open corridors have no name. No file here says which map each leads to.
- The statues have no label, since no file gives them a name.
""")
