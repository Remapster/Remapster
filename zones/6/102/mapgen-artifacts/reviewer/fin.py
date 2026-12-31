import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map is clear and complete: one tunnel from the exit to Uleguerand Range round two bends to the ice hall, which ends at the brown pit. "
 "Walls, exit, name and arrow fit the data. One blemish: a line at the north corner of the hall cuts off ice that runs on.")
d['new']=[{"role":"cartographer","cell":"G-6/a2","box":[776,672,850,750],"ids":["wall-1","wall-3"],"severity":"low","category":"correctness",
 "title":"wall-1 closes the hall where the ice runs on to the north-west",
 "text":"The upright end of wall-1 from 845,727 to 845,746 looks like rock, but the height map has no face there: the hall's ice goes on as a narrow shelf north of the pit, from 48.9 yalm at 846,732 down to 46.1 at 788,683, a smooth slope of about 16 degrees along its length. It only gets steep (about 60 degrees) near 776,671. So the handoff chasm-shelves-left-out is right about the ice farther west, but not about this piece. Nobody is known to get there, as the unseen wall from 803,837 to 882,771 stops people before it; that is why this is only low. Right would be: the shelf as floor that nobody reaches (F-03), with pale lines, from the hall to about 780,675, between the pit's north edge (wall-3) and the rock from 841,721 by 825,705 to 808,673, and no line across its start. The rest of wall-1 and wall-3 is right. Also in: F-6, F-5."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
