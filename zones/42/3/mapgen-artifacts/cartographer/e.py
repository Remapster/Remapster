import json,re
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L1132,863 L1132,824 Z"/>','L1132,863 L1132,824 L1128,821 L1114,819 L1101,821 Z"/>')
for i in ('floor-4','floor-5'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
r('d="M1124,877 L1130,871 L1132,863 L1132,824"/>','d="M1124,877 L1130,871 L1132,863 L1132,824"/>\n<path id="wall-north-end" data-layer="walls" class="rm-s-wall" d="M1096,824 L1101,821 L1114,819 L1128,821 L1132,824"/>')
r('L1038,1269 L1038,1280"/>','L1038,1269 L1038,1280"/>\n<path id="wall-south-end" data-layer="walls" class="rm-s-wall" d="M1010,1280 L1038,1280"/>')
open(p,'w').write(s)
A=["decorator","reviewer"]
json.dump([
{"id":"north-tunnel-closed","for":A,"text":"The exit at I-7 is gone in this zone (row 3 of the brief's table). The floor now ends where the walkable floor ends, with a wall across; the original has an open way there. No exit label. In 3D the end is plain black, not a rock face, and the game map draws no clear line there: the wall follows E-01.","applies_to":{"box":[1088,812,1140,880]}},
{"id":"south-tunnel-closed","for":A,"text":"The exit at H-9 is gone (row 2 of the table). Its zone line was at y 1158, but the tunnel stays open and walkable beyond it, down to y 1280, where the data ends. So the wall stands at y 1280 and not at the old zone line. No exit label.","applies_to":{"box":[1004,1130,1070,1286]}},
{"id":"banner-not-drawn","for":A,"text":"Row 1 of the table (tb_hata02, tb_h_rope06) is a banner on ropes, hung high over the hall's south-east edge. It changes no floor or wall, so the walls and floors stay as in the original.","applies_to":{"box":[1036,1060,1052,1076]}},
{"id":"original-kept","for":["reviewer"],"text":"Everything else is the approved original's, unchanged: the free end of ledge-t54909, the drops with no line and the ways to 42/1 and 42/2 with no drawn floor that lint, drops and reach name were there before this round.","applies_to":{"box":[955,955,1090,1105]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 42/3, round r0

This map is an alternate of 26/3. There were no remarks and no findings. I changed only the places the brief's table lists.

- **Row 3, I-7, gone exit:** the way past the north tunnel is removed. The floor goes to the end of the walkable floor (y 819) and a wall closes it (`wall-north-end`).
- **Row 2, H-9, gone exit:** the way past the south tunnel is removed. The tunnel is walkable down to y 1280, so the wall stands there (`wall-south-end`), not at the old zone line at y 1158.
- **Row 1, H-8, new banner and rope:** nothing drawn. It hangs high over the hall and changes no floor or wall.

## Left as in the original

`svgq.py finish` still names a free ledge end, some drops with no line and four ways to 42/1 and 42/2 with no drawn floor. All were in the approved drawing, and the table does not list them.

## Unsure

- Nothing in the 3D data closes either tunnel: the north one ends in black, the south one at the edge of the data. The walls follow E-01 (a way whose exit is gone is closed).
- Whether players are stopped in the south tunnel before y 1280 cannot be seen in the data.
""")
