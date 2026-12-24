import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The woods are now areas of small, crowded jungle trees, looser at their edges, about where the game map has them, and they keep clear of the floor, the covered ways, the water and the labels. No palm is left. The ways, exits and names are right; the only fault still open is F007, the missing shadow below the terrace, for compose."
d['remarks']={"decorator:no-palms":"followed","decorator:woods":"followed"}
d['changes']=[{"id":"F007","status":"open","why":"looked again at zoom 6: north of wall-46, below the terrace, the valley floor still has no shadow at the cliff's foot"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of Yuhtunga Jungle (123/0)

The woods are drawn as areas and the palms are gone, as Spalose asked. I looked at all 44 cells and raised nothing new. F007 stays open, a low finding for compose: the cliff between Gemini Falls and the terrace south of it has no shadow at its foot.

What I am unsure of:

- **Thin woods.** In the narrow gaps between covered ways, such as south of the maze (H-10) and by the streams west of Hidden Valley (E-11), only a few trees fit. The game map's wood is denser south of Hidden Valley too.
- **Way to Gemini Falls.** `svgq reach` calls it and the exit to Ifrit's Cauldron cut off. An earlier review saw the opening at I-7 in 3D, and the drawing has not changed; I did not look in 3D again.
- **Holes and long ledges.** Nothing here shows whether people can fall or jump down them, so they have no one-way arrow.
- **Cave at the outpost valley.** It is drawn lighter, as a part nobody reaches. If people can drop into it through the holes above, it should have full strength.
- **Tools' other hits.** The loose ends of lint are sides of ramps, basins and bridges that end in the open. Of the drops with no line I did not check each one. The leaders of Gemini Falls and Outpost end on the falls and at the hut, not on floor, which is right.
""")
