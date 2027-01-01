import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads well: every way and passage is open, and the wanted small red arrow from the ring down to the terrace of the lower tunnel is in, across the closed rim line. The specks in the floor's tone are gone. I found no new fault."
d['remarks']={"decorator:ring-to-terrace-h7":"followed: drop.ring-terrace (size 0.4) crosses the closed rim line at about (1027,877), its tail on the ring and its head on the terrace, tip at about (1026,890), clear of the terrace's edge and of drop.tunnel-mouth, which stayed; no other arrow was added on the ring"}
d['new']=[]
d['changes']=[{"id":"F007","status":"fixed","why":"At H-3, D-12 and H-13 the lighter tone now fades evenly from wall to wall; no specks or islands are left."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
s="""# Review of 205/16, Ifrit's Cauldron, r0 of the run for ticket #1889

All 48 drawn cells looked at, and every route walked again. The remark ring-to-terrace-h7 is followed: a small red arrow leads from the ring down to the terrace at H-7. F007 (specks in the floor's tone) is fixed at all three spots. No new finding.

"""+s[s.index('## What I am unsure of'):]
r("## What I am unsure of\n\n","## What I am unsure of\n\n- **The way on from the terrace at H-7.** `stops.geojson` has an unseen wall along its south edge, between about (1022,904) and (1035,902). drop.tunnel-mouth leaves the terrace west of that, and no-drop-ring says that drop is right, so I left it.\n")
r("the cartographer's note says that it draws the ring whole, which I do not see.","the cartographer's note says that it draws the ring whole, which I do not see, also not in this review.")
r("Open; the three pits in the chamber can be walked round. Raised: specks at H-3.","Open; the three pits in the chamber can be walked round. The specks at H-3 are gone (F007).")
r("out at the terrace, down by the red arrow.","out at the terrace, down by the large red arrow.")
r("- Map 17 (G-6) to the ring","- The ring (H-7) to the terrace, and on to map 18 (lower) or the crater floor: down by the new small red arrow, one way. The rim line is closed under it, so it reads as a drop and not as an opening.\n- Map 17 (G-6) to the ring")
r("Raised: specks at D-12.","The specks at D-12 are gone (F007).")
r("Raised: specks at H-13.","The specks at H-13 are gone (F007).")
r("I did not go through the lower ones one by one, but for J-11.","Of the lower ones I placed the two longest, at (716,903) and (820,1017), by their position only: they run along a wall, within about 10 px of it, so they need no line (W-05). The rest I did not go through one by one.")
open(p,'w').write(s)
