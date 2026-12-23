import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clean and fits both the measured floor and the game's map. All ways are open, the walls join, and the one name, Beaucedine Glacier, stands where the game prints it. The west wing, the south-east wing, the second south room and the glacier passage come from the game's map only."
d["coverage"]["G-11"]="way out fades, then the arrow leads down to the label Beaucedine Glacier; as on the game's map. The label has no link, see the finding"
d["new"]=[{"agent":"data","cell":"G-11","box":[800,1374,1012,1590],"ids":["exit.beaucedine-glacier"],"severity":"low","category":"missing","title":"the exit to Beaucedine Glacier is not in the exit data",
"text":"The game's map has an arrow and the name Beaucedine Glacier at the south end of the passage, but exits.json is empty and the brief lists no such exit. The decorator added the label by hand, so it has no link to the zone. The drawing is right. What is wanted: the exit in the data, or the zone's link set on this label."}]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 9/11

No fault for a role. One low finding for the data: the exit to Beaucedine Glacier has no link.

Unsure of:

- The west wing, the south-east wing, the second south room and the glacier passage are drawn from the game's map alone. This map's 3D data has nothing there, so their shapes, heights and doors could not be checked, and their openings are drawn as wide as the game's map has them.
- The exits z09u, z09y and zi9c lead inside Pso'Xja and stand in passages. exits.json lists no label for them and the game's map marks nothing there, so the map says nothing about them. Someone who knows the zone may want a mark.
- The three narrow doorways of the north rooms follow the measured floor; the game's map draws them as wide as the passage.
""")
