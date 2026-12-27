import json
W={
'F001':'All nine are closed outlines with the brown of a pit, the same as on maps 3, 5 and 17, and the way past each is open.',
'F002':'The tan patches are gone; only the pit fill shows.',
'F003':'Both corner pits are closed and brown like those of the other maps, and the way round each corner is open.',
'F004':'The gold is gone; both places read as pits, as on the other maps.',
'F005':'Both pits are filled brown up to their lines and match the pits of map 16.',
'F006':'The sides are solid now and fade out, as on map 16 and at every other passage.',
'F007':'The hole is gone and the crater floor runs on round the lava.',
'F008':'The lava is one gold shape at the same place and of nearly the same size and shape as on maps 2 and 18. Its line is darker than on those two, which fits: only here can people walk up to it.',
'F009':'All five have the darker fill of a pit; the two large holes stayed holes.',
'F010':'The side caves have floor and solid walls, and the walls under the rock bridge are dashed: the same drawing as on map 16.',
'F011':'Both chambers have ledges at the drop, in the same manner as map 5, and every tunnel mouth is open.',
'F012':'All three chambers have ledges at the drop with the shelf behind, in the same manner as maps 3 and 5, and the tunnels and passages are open.',
'F013':'The crack is gone; the tunnel looks like the one on map 1.',
'F014':'The corner pit is drawn and filled like the one on map 1, with the way past it open.'}
json.dump({'format':'remapster-review-delta/1','summary':'All 14 findings are fixed. Pits, the lava of the crater, the side caves of the twin holes and the ledges now look alike on every map that has them, and all 16 passages are open on both maps. Nothing new.','new':[],'changes':[{'id':k,'status':'fixed','why':v} for k,v in W.items()]},open('out/review-delta.json','w'),indent=1)
