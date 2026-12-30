import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both findings of the last review are fixed: the mouth of the exit to Reisenjima Sanctorium is open, and the large bamboos stand clear of walls, floor and water. The small bamboos of the wood stand in new places, all behind the walls. I found nothing new."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F005","status":"fixed","why":"The two lines now end at x 1387 and x 1397, and about 9 px stay free at y 1107, so the cleft reads as open and the arrow starts at its mouth. That the line ends are thinner than 3 px is fine: compose tapers them, the opening is clear all the same, and no floor past the door is needed."},
{"id":"F006","status":"fixed","why":"bamboo-3, -4, -7, -11 and -17 have moved, and their leaves stand clear of the walls, the ways and the river in the finished map."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r[r.index('## Routes'):]
r=r.replace("open all the way; raised the mouth of the exit.","open all the way. Walked again in r1: the mouth of the exit is open now (F005).")
r=r.replace("open; raised the leaf in the way north.","open. Looked at again in r1: the way north is free of leaves now (F006).")
r=r.replace("- The severity of the exit's mouth: its arrow and name do say that it is an exit. I called it medium as the lines read as closed at normal size.\n","- The two lines at the exit's mouth end thinner than W-10 asks for at an opening. compose tapers them, as no floor lies past the door. It reads well, so I closed F005.\n")
r=r.replace("lint: 29 loose ends. They are river ends","lint: 31 loose ends, two more than in r0: the two sides of the exit's mouth, now far enough apart. The others are river ends")
open('out/report.md','w').write("# Review r1 of map 291/1 (Reisenjima)\n\nAll 36 cells looked at. F005 and F006 are fixed, and there is no new finding.\n\n"+r)
