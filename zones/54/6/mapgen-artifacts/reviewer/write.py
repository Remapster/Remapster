import json
from PIL import Image
im=Image.open('scratch/drops.png').convert('L')
for x,y in ((1117,972),(1117,980),(1124,980),(867,1132),(860,1132)):
    print('shadow',x,y,im.getpixel((int((x/4-206.75)*4),int((y/4-231.25)*4))))
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map is sound: the walls follow the floor of the data closely, both passages are open, both dead ends are closed, "
 "and the two ledges with the ramps round them can be read. The only fault is a faint band across the floor at the southwest passage, for compose.")
d['coverage'].update({
 "G-8":"the bend of the tunnel follows the data and the game map, walls join, the way is open",
 "G-9":"three rock pillars, the boulder and its ledge are right, the ramp round by north and west is open, the passage to 54/2 is open and fades; a faint band crosses its floor at y 1151 to 1153",
 "H-9":"both tunnels end at rock, as in the data and on the game map; crates and planks are rightly left out"})
d['new']=[{"role":"compose","cell":"G-9/b2","box":[858,1150,870,1154],"ids":["floor-1","floor-3","context.shade.0"],
 "severity":"low","category":"design","title":"A faint darker band crosses the floor at the passage to 54/2",
 "text":"From y 1151.4 to 1153 a straight strip about 1.6 px high runs across the mouth, a little darker (#e4c07a) than the floor above and below it (#e6c47e). No grid line runs there. The shade of the way past the passage (context.shade.0, clipped by rm-clip-way-0) begins at y 1151.4, while the map's own floor reaches to y 1153, so both seem to shade the strip. The floor should go on without a seam (E-02). The clip of the north passage overlaps in the same way, but there the grid line at y 832 covers the strip."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 54/6

One finding, low, for compose: a faint darker band across the floor at the passage to 54/2. Nothing for the roles.

What I am unsure of:

- **Ledges without a red arrow** (I-8 and G-9). The ground drops about 5 to 6 yalms and a ramp leads round. Whether people can drop there is not confirmed, and the arrow is longer than the cave is wide. I accept the decorator's reasons. An editor who knows the spot may decide otherwise.
- **Shadow at the foot of those two ledges.** It is there but very faint. I take this for the rule that narrow ways stay light (H-06), and did not raise it.
- **Gate in the north passage** (I-7, near y 838). It is about 8 px wide in a tunnel of about 12 px. Its posts stand out about 2 px on each side, close to the size that may be left out (W-07), so I did not ask for them. Whether the gate needs a key is not known.
- **Exit z1i7** of the brief lies far from all floor of this map. I agree that nothing is drawn for it.
""")
