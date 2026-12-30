import json
p='out/review-delta.json'; d=json.load(open(p)); c=d['coverage']
c['E-11']="unchanged: Scorchvale name clear, cliffs clean"; c['E-12']="unchanged: bay closed by one line"
d['summary']="Both findings of the last review are fixed: the way from the plateau ruin to exit z3hc is open, and the leader of z3ho stands clear of the ledge. The whole desert and the clear map numbers are still as the ticket asks. Only one low finding for compose is left, on how trench ends are cut."
d['new']=[]; d['remarks']={}
d['changes']=[
{"id":"F006","status":"open","why":"compose did not change: the ends at (491, 1430) and (501, 1430) are still square at full width, while those of the ruin at (1237, 1098) narrow to half"},
{"id":"F008","status":"fixed","why":"ledge-12 is gone; the mouth is open from x 524 to 532 between the dashed sides, wall-175 and wall-177 end at its two sides, and two short treads show the steps"},
{"id":"F009","status":"fixed","why":"the leader passes about 4 px below the end of ledge-4 and its dot stands in the open mouth of its dashed way, clear of the dashes"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
q='out/report.md'; s=open(q).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
i=s.index("All 68 cells"); j=s.index("The ticket's two points")
s="# Review r1, map 125/0 Western Altepa Desert\n\nThe ten cells round the changes were looked at again; the other cells are as in review r0. F008 (the mouth of z3hc) and F009 (the leader of z3ho) are fixed. F006 (compose, low) stays open. There is no new finding.\n\n"+s[j:]
r("the cave is clear, but ledge-12 shuts the way from the ruin to the exit. Raised.","open all the way since ledge-12 is gone (F008).")
r(" The leader of z3ho touches a ledge. Raised."," The leader of z3ho is clear of the ledge now (F009).")
r("- **One-way arrow on the high plateau.**","- **The seven red arrows.** At the five mouths I measured, the sill lies about 2.6 yalm or more over the trench floor. The cartographer reports a small landing beside some of them, about 1.5 yalm from the opening (mouth-drops). If people can step across, those ways are open both ways. ruin-drop-arrows asks for the arrows, so they stay until somebody tries it in the game.\n- **One-way arrow on the high plateau.**")
open(q,'w').write(s)
