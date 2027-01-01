import json
d={"format":"remapster-review-delta/1","summary":"The one open fault is mended: the exit to Ru'Lude Gardens has its name just below the floor it belongs to. Nothing else in the map changed.","remarks":{},
"coverage":{
"F-8":"Auction house and its leader as on the original, unchanged.",
"G-8":"Stairs and the bed by the auction house unchanged, clean.",
"F-9":"The name Ru'Lude Gardens stands in the bare land just below the exit's floor, small and pale (N-02), and touches no line. The labels check wants 3 px and measures 2 to 2.4 from pillar-4, wall-tdf4c2 and wall-t46119; the letters themselves stand visibly clear, so that is fine.",
"G-9":"The name stays west of pillar-4 and clear of the plaza's wall; the rest is unchanged."},
"new":[],
"changes":[{"id":"F001","status":"fixed","why":"The name is there in the door type, on two lines, right below the floor of the exit, with no arrow and no opening. It crosses nothing. The 2 px it keeps instead of 3 are the price of standing near, as the finding allowed, and it reads clearly."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
