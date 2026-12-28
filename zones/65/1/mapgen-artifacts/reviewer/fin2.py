import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({'I-11':'arrow starts below door _1t4 on the high side and crosses only its own drop; clean','J-11':'arrow tip ends short of the small step below, tunnel mouth at its true width; clean','I-12':'west half of door _1t5 and the dashed way past it join the wall; clean','J-12':'east half of door _1t5 joined, both passages open; clean'})
d['summary']='Both open findings are put right: the ways past the north chamber in G-6 have dashed sides, and the four big doors show as two short lines with an opening as wide as the door. Nothing new was found; the map is done as far as this review can tell.'
d['changes']=[
{'id':'F008','status':'fixed','why':'floor-32 and floor-33 have dashed sides now, as the other tunnel ends. Not a duplicate of F001: that one was about the tunnels being closed, which stays fixed; this one was only about how the sides of the new ways look'},
{'id':'F009','status':'fixed','why':'_1t1, _1t3, _1t4 and _1t5 each have two short built lines joined to the walls, with an opening of about 6 px between their ends; the ways through stay open'}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
