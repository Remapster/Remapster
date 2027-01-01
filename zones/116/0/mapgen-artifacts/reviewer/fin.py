import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three Horutoto towers stand upright on their places, as the three new remarks ask: no rooms, stairs or dashes are left, the cliff runs on unbroken behind them, and each name has a leader from the foot of its tower. All seven exits can be reached and nothing closes a way. Nothing new was found; two low findings for compose stay open, the seam in the northern way to West Sarutabaruta and the faint rectangle beside the north pond."
d['remarks']={
"cartographer:horutoto-towers-no-floor":"followed: no room, ring, doorway, stairs or dashed lines at the three towers; the field's floor runs on, and so does the cliff north of the north tower and east of the east tower",
"decorator:horutoto-towers-on-their-place":"followed: rm-tower-horutoto at 40 by 53 px with its foot at (976,440), (1328,952) and (1232,1400); no stairs, nothing seen from above",
"decorator:horutoto-towers-leaders":"followed: dots at (976,434), (1328,946) and (1232,1394), no arrows; the north leader passes east of its tower and runs up, the east one runs east, the south one straight down"}
d['new']=[]
d['changes']=[
{"id":"F005","status":"open","why":"The rectangle of floor-27 in F-10/d2 is still there: at y 1262 the tone steps from (237,208,142) to (236,204,137) at x 800, and back at about y 1280 on x 816. It can be made out at zoom 2. For compose; low."},
{"id":"F007","status":"open","why":"The seam is still there: on y 541 floor-1 is one even (236,204,137) from x 667 to about x 683, then the field's floor starts at (238,210,153), and floor-1 ends at x 667 without a fade. For compose; low."}]
json.dump(d,open(p,'w'),indent=1)
