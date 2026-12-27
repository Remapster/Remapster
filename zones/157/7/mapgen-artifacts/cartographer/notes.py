import json
json.dump([
{"id":"F002","reply":"fixed","text":"ledge-5 now closes the head from (775,832) to (813,832), where the hall height picture steps from 107.8 to 95.9 yalm. wall-tb4951 ends at (813,832), and the arc to (795,876) is gone. wall-t57898 keeps only the short piece from (777,847), where the hall's outer wall meets it. The foot stays open. I also took out floor-3, the way past the cut in context: it lay unseen under the hall floor and would now lead on behind a ledge. One thing to weigh: the stairs do not end here. In the view of the whole zone people walk on across y 832, up over the south-west quarter to 157/8. So the ledge is true for the hall below, but it crosses that passage (E-01, W-04). I followed the finding for the match with 157/8.","changed":["ledge-5","wall-tb4951","wall-t57898","floor-3"]},
{"id":"F003","reply":"fixed","text":"The block now has four bowed sides that meet in corners at (974,974), (1074,974), (1074,1074) and (974,1074), and the hole in the hall floor follows them. wall-t01488 is not in my sandbox, so I drew the shape from your description and this map's height picture. Please compare it with 157/8: the sides reach out to 965 and 1083.","changed":["wall-tb7395","floor-1"]}
],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='stairs-past-the-cut':
        e['id']='stairs-head'
        e['text']="Spiral stairs up to 157/8. People step on at the south edge, x 832, y 851 to 889, coming from the west, and climb counter-clockwise by the east and north (height 96 to 108). At the head, y 832, x 775 to 813, a ledge marks the drop of about 12 yalm to the hall floor (F002). The stairs go on overhead from there to 157/8, over the south-west quarter, so the link to 157/8 belongs at this head. The game map draws the ring on to about (828, 888)."
    if e['id']=='stairs-treads': e['text']=e['text'].replace('to the cut at y 832 in the west','to the ledge at y 832 in the west')
    if e['id']=='centre-block': e['text']="The middle of the hall is a closed block, neither a hole nor a pit. Its four bowed sides follow the data and are to match 157/6 and 157/8 (F003); the game map has a plain square."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
s('round r0\n\nNo remarks and no findings were open.','round r1\n\n## This round\n- F002: a ledge at the head of the spiral stairs; the wall over the flat hall floor is gone, and so is the unseen floor past the cut.\n- F003: the block in the middle has four bowed sides with corners at (974, 974) and its mirrors.')
s('open at the foot in the south and at the cut in the west','open at the foot in the south, with a ledge at the head in the west')
s('- Past the cut the walls of the stairs run on a short way over the hall floor, as on the game map, and end free.\n','')
i=r.index('- How far the stairs'); j=r.index('\n',i)
r=r[:i]+"- The ledge at the head of the stairs: right for the hall below, but the stairs go on overhead to 157/8, so it crosses a passage (E-01).\n- Whether the block matches 157/8 to the px: that drawing is not in my sandbox."+r[j:]
open('out/report.md','w').write(r)
