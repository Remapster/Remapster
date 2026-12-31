import json
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id']!='climb-arrows']
h.append({"id":"climb-arrows","for":["reviewer"],"applies_to":{"box":[832,1124,944,1252]},"text":"The two red two-way arrows climb.west (852, 1156) and climb.east (915, 1219) are meant: the remark climbs-two-way-arrows asks for them, size 0.5, and E-09 has them at a climb. This takes the place of the settled finding F001, which had such arrows taken out under an older rule. ledge-tc9130 and ledge-1 are unchanged in the drawing; the light border of the arrow fades the line where it crosses, as E-09 says. The game map draws neither ledge nor arrow."})
json.dump(h,open(p,'w'),indent=2)
p='out/report.md';r=open(p).read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
i=r.index('- **Water**')
r="""# Decorator, map 268/1, round r0

Remark climbs-two-way-arrows: done. The red two-way arrow (`rm-two-way`, size 0.5, turned 90 degrees) stands across each of the two climbing ledges, at G-9 (852, 1156) and G-10 (915, 1219), one head on each level, with no vine. The ledge lines are not changed. This takes the place of finding F001 of 2026-12-27. Nothing else of the decor or the labels changed.

"""+r[i:]
sub("- **Climbing walls**: no sign of ours; the two ledges stay as drawn, and the climbing markers stand beside them.","- **Climbing walls**: the two arrows above.\n- **South pool**: no sign for the boat crossing, as the cartographer's remark east-shore-full-lines asks.")
r=r.rstrip()+"\n- Climbing up needs the key item Climbing, and that part was not tried in the game. The two-way arrow does not show it. No key sign (E-14) is drawn, as no remark asks for one.\n- In the preview no clear shadow shows on the lower, north side of the two ledges, so the arrows do not tell which side is high. That is F002, open for compose.\n"
open(p,'w').write(r)
