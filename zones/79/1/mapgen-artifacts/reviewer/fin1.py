import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['G-11']="unchanged: coast clean, arrow to Nashmau clear"
d['summary']="The camp's portal now has the name of its zone, and the two small ponds in F-10 are drawn and filled, with the way between them open. Nothing else changed and no new fault was found. Only the uneven ends of the ruin's walls are left, for compose."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F006","status":"open","why":"Still so at zoom 8: wall-19 and wall-77 narrow toward their open end, all other open ends of the ruin's walls are cut off square. compose has to treat them alike (W-10)."},
{"id":"F008","status":"fixed","why":"Aht Urhgan Whitegate stands on the sea at 1712,1200 in the small type of a door, without an exit arrow. Its leader runs clear between the two older names and their leaders, and its dot stands on the camp's floor at 1411,1170, where the data has door _274. That is 13 px from the brief's point, which the brief calls not exact. The long leader is fine, as no nearer place is free."},
{"id":"F009","status":"fixed","why":"wall-81 and wall-82 close the two hollows against the banks at the places the brief gives, both are filled with pond water, and the way between them is open from side to side."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## Routes'); b=r.index('## Unsure')
rt=r[a:b].replace("Two small water hollows beside the way there are not drawn: raised.","The two small ponds beside the way (F009) leave it open.").replace("has no name: raised.","has its name now, with a leader from the camp (F008).")
u=r[b:]
i=u.index('- **Runic portal.**'); j=u.index('- **Check messages')
u=u[:i]+"- **Place of the runic portal.** The leader's dot stands at door _274, 1411,1170, where the decorator saw four small posts in the texture. The brief has 1407,1158 and calls it not exact. I did not confirm the spot in the game's 3D view.\n"+u[j:]
u=u.replace("**Check messages on the two camp names.** They stand on the sea, and a grid line runs through Leujaoam Sanctum. The remarks give these places","**Check messages on the camp's names.** All three stand on the sea, and a grid line runs through Leujaoam Sanctum. The remarks give the places of two, and the third has no room on the land").replace("765 drops","762 drops").replace("their lines have not changed since","the lines have not changed since")
h="""# Review r1 of 79/1, Caedarva Mire

F008 (name of the camp's runic portal) and F009 (two small ponds in F-10) are fixed. There are no new findings. F006 (ends of the ruin's walls, low, compose) stays open, so nothing goes back to the cartographer or the decorator. The 17 cells of this review were looked at, and the routes near the changes walked again; the other routes are from r0.

"""
open('out/report.md','w').write(h+rt+u)
