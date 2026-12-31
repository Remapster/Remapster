import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All five new remarks are followed, and the three floors changed on master are as wanted: floor-32 and floor-33 are out behind the new walls at G-6, floor-4 keeps its solid sides. Ways, exits, passages, doors and names hold up against the data and the game map. No new finding, and F010 is fixed."
d["remarks"]={
"cartographer:low-banks-go-on":"followed: ledge-165 to ledge-174 and the longer west end of ledge-65 draw the banks at F-8, H-8, I-9, J-9 and J-10 along the edges in the height map, each with its short gap where the remark leaves it open",
"cartographer:g6-tunnels-end":"followed: a wall closes each tunnel at x 864 and x 928, floor-32 and floor-33 are gone, door and ledge-72 are still there, and there is no name, arrow or sign",
"decorator:arrows-clear-of-ledge":"followed: all six are 0.55 of the size, cross the middle of their ledge about square in the directions asked, and head and tail are clear of ledge and walls; the other three stay",
"decorator:b4-exit-arrow-back":"followed: arrive.b4 is out, the brown arrow runs up from the open tunnel end and the name stands above its head; drop.c4 stays",
"reviewer:ends-and-exit":"followed: neither the brown arrow at B-4 nor the closed tunnels at G-6 are raised, and no label or link is asked for there"}
d["new"]=[]
d["changes"]=[{"id":"F010","status":"fixed","why":"Cropped all six arrows at zoom 14: at C-4, E-9, both at G-9, I-10 and K-11 the red of the head is clear of the ledge and the tail ends on the high side, so each ledge fades only under the shaft. arrive.b4 is gone, as b4-exit-arrow-back asks."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); r=r[i:]
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("clear; one drop with its arrow. People only arrive at B-4.","clear; one drop with its arrow, so nobody gets back up to B-4 from the court. B-4 is an ordinary exit with its brown arrow.")
sub("clear, the door is open.","clear, the door is open; the chamber's two short tunnels end at a wall.")
sub("and by I-10 (one-way, with its arrow): clear.","and by I-10 (one-way, with its arrow): clear. The new bank lines at H-8 and I-9 leave the way between the two halves of the middle court open.")
sub("- Northwest court to the pool (D-8) and the southwest court (E-8, F-8): clear.","- Northwest court to the pool (D-8) and the southwest court (E-8, F-8): clear. The new bank lines beside the creek close no way.")
sub("- East court to the passages at J-12,","- North half of the east court to its south half, by J-9 and J-10: clear between the new bank lines.\n- East court to the passages at J-12,")
import re
r=re.sub(r"- \*\*B-4\.\*\*.*\n","",r); r=re.sub(r"- \*\*North chamber at G-6\.\*\*.*\n","",r)
r=r.rstrip()+"\n- **Short bank lines in the open.** The new lines at I-9 and J-10 stand alone on the court floor. They follow the height map and are wanted, but at full view a player may not see at once what they are.\n"
head="""# Review of map 65/1 (Mamook), regeneration for the banks, the tunnels at G-6, the arrows and the exit at B-4

All 55 cells looked at. No new finding; the one open finding, F010, is fixed.

- **Ticket.** The changes from master are all there: floor-32 and floor-33 are out, and floor-4 at L-10 is still marked as not covered, with solid sides.
- **Remarks.** All five new ones are followed. I compared the bank lines at F-8, H-8, I-9, J-9 and J-10 with the height map, and cropped the six moved arrows at zoom 14. The older remarks for G-8 and H-7 still hold.
- **Checks.** Labels, leaders, doors and reach are clean. Lint names 41 loose ends: ledges that stop at a slope, the new bank lines, and one end of a footbridge's side. Its eight stubs are the sides of the four big doors. The seven spots of decor-check are the houses and rocks, drawn on their wall on purpose. Nine drops have no line near: six of 5.4 to 9.3 yalm that are only about 2 yalm long, and three of 1.3 yalm or less. I did not crop these nine.

"""
open('out/report.md','w').write(head+r)
