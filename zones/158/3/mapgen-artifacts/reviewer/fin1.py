import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both new rules of the ticket are met: the wells of both stairs are brown pits, and the teleport in the south-west chamber has the name Stellar Fulcrum. Nothing else changed. The map is clean, with no open finding."
d['new']=[]
d['changes']=[
{"id":"F005","status":"fixed","why":"wall-2 and wall-3 have data-pit and both wells are filled brown right up to their line. The cartographer's correction is right and my text was wrong on the height: measured round both wells, the rim is about 1.2 to 1.5 yalm over the floor at its posts but only about 0.6 to 0.9 between them, under the climb of 1 yalm. The pit rests on W-12, which names the same tower as its example, and on the ticket, not on the height."},
{"id":"F006","status":"fixed","why":"The label Stellar Fulcrum, type door, stands just under the chamber, small and pale, clear of the wall and of the horizontal grid lines, with no arrow. At 40 px it needs no leader (N-10). It is no duplicate of F002, F003 or F004: those are about the tower's outline, the platform's shape and its step lines, and none asks for a name."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('# The walk')
r="""# Review r1 for the regeneration ticket, map 158/3

F005 and F006 are fixed, nothing new, none open. The 17 cells that changed or lie next to a change were looked at. The map now has both rules of the ticket: the wells of both stairs are brown pits (W-12), and the teleport in the south-west chamber is named Stellar Fulcrum (N-02).

"""+r[i:]
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("the way down is open and fades. Raised the fill of the well.","the way down is open and fades; the well reads as a pit (r1).")
sub("Raised the missing name.","The name under the chamber says where the platform leads (r1).")
sub("which is right by the data. Raised the fill of the well.","which is right by the data. The well reads as a pit (r1).")
a=r.index('- **Rim of the wells.**'); b=r.index('- **Dashes at')
r=r[:a]+"""- **Rim of the wells.** For an editor: it is lower than review r0 said. Measured on the height map it is about 1.2 to 1.5 yalm over the floor at its posts, but only about 0.6 to 0.9 between them, less than the 1 yalm people walk up. On the north-west side of the north-east well the height map shows no rim, though the 3D view does. So the data does not prove that people are kept out. The wells are pits because W-12 names a well of this same tower (158/2, G-10); I cannot compare that one from here. If somebody gets over the rim in the game, both wells here are holes (W-11).
"""+r[b:]
open('out/report.md','w').write(r)
