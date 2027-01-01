import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The ways, huts, tunnels and exits match the game map and the data, and all four exits can be reached. Elevator is now small, slanted and pale, as the ticket asks. A place nearer the lift was looked for and there is none, so its leader still crosses four lines; nothing new was found."
d["remarks"]={"decorator:ticket-2026-12-31":"followed"}
d["changes"]=[{"id":"F002","status":"fixed","why":"Looked at on the new map: Elevator has the type door, small, slanted and pale, at 916,731 to 1004,759, clear of walls and grid lines. The leader still crosses four lines, more than N-11 allows, but the reply's reason is good: the strip between the plank bridge and the lift is cut by the grid line y=832, and labelspot finds only boxes that cross a wall or lie no better. The word is easy to tie to the lift, so that stays as it is."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
a=r.index('All 24 cells'); b=r.index('## Routes')
r=r[:a]+"""All 24 cells were looked at again, and the routes walked on the new map.

**The ticket is done.** Elevator has the type `door` now: small, slanted and pale (E-10). F002 is fixed. The decorator looked for a place nearer the lift and found none; `labelspot` agrees. The word and its leader stay where they were.

Nothing new was found, and no finding is open. F001 (height tones) stays accepted; the remark south-exit-arrow-off-terrace is still followed.

"""+r[b:]
i=r.index('- **Leader of Elevator'); j=r.index('- **Height tones')
r=r[:i]+"""- **Leader of Elevator (H-6, H-7).** It still crosses four lines, where N-11 allows its own building and one more. I accept it, as every nearer box crosses a wall or a grid line, or would only be about 13 px closer with the same four lines crossed. An editor may see it otherwise.
"""+r[j:]
r=r.replace("(not again now)","(not again in this review)")
open('out/report.md','w').write(r)
