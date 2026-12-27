import json
s=open('scratch/draw.py').read()
for a,b in [("1063,995 1061,989 1067,990","1063,995 1062,990 1067,990"),("1066,1051 1059,1056 1054,1054","1066,1050 1059,1055 1054,1053"),("1052,1064 1057,1061 1059,1066","1052,1064 1057,1062 1058,1066")]:
    assert s.count(a)==1; s=s.replace(a,b)
open('scratch/draw.py','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='lava-pools': e['text']="The five closed ledges in the great hall are the shores of lava pools, 1.1 to 2.5 yalm down to the ground the data has over the lava. They are no pits, because the data lets people stand there. The lava is inside each line. In the three big ones it is C-shaped: the rock it bends round is hall floor, joined to the hall by a neck people walk over, so put no lava and no line on it. The two round pools have a small rock in the middle that is not drawn; the decorator may add it."
    if e['id'] in('pool-1','pool-2','pool-3'): e['text']="The C-shaped lava of a big pool: a drop all round the C, so an island on purpose. The rock inside the bend is hall floor and not part of it."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"You are right: I measured the three lines again and none has a step over 1 yalm. Each ledge now encloses only the C-shaped lava and runs back along the edge of the rock, so the rock is hall floor and its neck is open. The narrow ends of the lava are drawn up to about 1 px wider than in the data. The handoffs lava-pools and pool-1 to pool-3 are corrected. The two round pools are unchanged.","changed":["ledge-431","ledge-432","ledge-433"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Lebros Cavern, 63/1: cartographer, round r0\n\nNo remarks and no findings were open. Everything here is drawn new.","# Lebros Cavern, 63/1: cartographer, rounds r0 and r1\n\n## Round r1\nF001, fixed: the ledges of the three big pools now follow the C-shaped lava, and the rock inside each is hall floor with its neck open. In r0 I had simplified them to closed rings, which shut those necks. Nothing else in the drawing changed; `brief.md` only gained my own handoffs.\n\nRound r0 had no remarks and no findings. The rest of this report describes that drawing, corrected where r1 changed it.")
r=r.replace("and the rocks in the pools are left out","and the small rocks in the two round pools are left out").replace("not at all 60.","not at all of them (60 in r0, NN in r1).")
open('out/report.md','w').write(r)
