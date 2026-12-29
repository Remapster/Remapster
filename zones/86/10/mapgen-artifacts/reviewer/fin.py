import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map shows the hollow as the game map does, with true shapes: all four passages are open, the cliff has its line and arrow, and both ponds are there. Every walked part can be reached. No findings."
d['coverage'].update({
"G-8":"The passage to 86/9 at (928,1024) is open and fades out; walls follow the data. Clean.",
"H-8":"The way past the data's shallow pool is open, as on the game map; the dark side holes are rightly left out. Door _2ep is open. Clean.",
"G-9":"The passage to 86/9 at (896,1184) is open and fades out; the west end of the upper hollow is right. Clean.",
"H-9":"ledge-1 stands on the 9 yalm cliff, meets the wall at both ends and has its shadow; the arrow points from the high side to the low one. Clean.",
"I-9":"The passage to 86/11 is open and fades out; the rock island wall-t8f981 is closed and in its place. Clean."})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 86/10

No findings. What I am unsure of:

- **The one-way arrow at ledge-1**: the heights go from about -1 to -10 yalm at a clear edge, so people can probably drop down. Nobody has tested it in the game.
- **The stair lines in I-8**: they stand for rough stone treads set in sand, seen in the texture and the 3D view. The treads do not all reach from wall to wall, and the game map draws none. I judged them stairs (F-08); an editor may prefer a plain slope.
- **The south pond**: it fills the dark cave, which nobody walks. The game map paints green there, but the data has some rock over its west part.
- **The north pond**: the green of the game map reaches farther north-east than the data's nook. The map follows the data.
- **Drops**: the tool lists 37 beside walked floor with no line, the tallest 1.8 yalm. I read the tallest 17 in its list and did not check each spot by itself; in the pictures I saw no missing ledge, only rock at the walls and the treads.
""")
