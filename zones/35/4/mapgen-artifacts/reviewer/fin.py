import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"J-12":"outer wall closed but for the arm, both pits whole, north and south ramps open, middle as on the game map",
 "K-12":"ring open to the west, towards its arm; all three legs stop clear of the wall, the room reads as one"})
d['summary']="Five separate halls, clean as before. The five rings at the ends of the arms are strong, open towards their arm and on three legs that now stop clear of the wall, so each end room reads as one. Whether they match the drawings of 35/2 and 35/3 cannot be seen from this sandbox."
d['remarks']={"decorator:ticket-2026-12-31":"partly: the five rings are stronger, open towards their arm and on three legs, and the legs end 6.7 to 7 px from the wall line. Not confirmed: that they are the drawing of 35/2, and that the legs are settled as on 35/2 and 35/3; neither map is in the sandbox (F001)."}
d['changes']=[
 {"id":"F001","status":"open","why":"Looked at all five: each is a stronger ring, open towards its arm, on three legs, as the finding describes. What is left is only the match with 35/2 (and 35/3) in size, line and leg length. Neither the decorator nor this review has those maps, so the decorator can do no more here without them: the zone review or an editor has to compare. The measures are in the handoff arm-rings."},
 {"id":"F002","status":"fixed","why":"On the finished map all three legs of each of the five rings stop clear of the wall: by decor.svg 7 px (back) and 6.7 px (sides) from the wall line, and compose left the gaps open. The floor runs round behind each ring and the room reads as one. Whether 35/2 and 35/3 end their legs the same way is carried in F001."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
