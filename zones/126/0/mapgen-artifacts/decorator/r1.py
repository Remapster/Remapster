import json,re
open('out/replies.json','w').write(json.dumps([{"id":"F002","reply":"fixed","text":"Delkfutt's Tower is now in two lines north of the tower, box (597, 578) to (743, 649), about 40 px above its crown, so it needs no leader. Nothing stands between the exit arrow and Behemoth's Dominion any more: that label is 82 px above the arrow, the tower's name about 140 px east of the arrow's tail.","changed":["place.delkfutts-tower"]}],indent=1))
p='out/report.md';s=open(p).read()
s=re.sub(r"- Behemoth's Dominion stands.*?\n(?=- )","- Behemoth's Dominion stands above its arrow, a little over the usual 80 px away. West of the arrow is only sea.\n",s,flags=re.S)
s+="""
## Round r1

- **F002**, fixed: Delkfutt's Tower is in two lines close above the tower, clear of the arrow to Behemoth's Dominion.
- The floorplan's changed walls: the sea still meets the coast everywhere and lies on no floor, so it stays. The north sea's outline crossed itself at its north-west corner, by the coast's end; that is put right.
"""
open(p,'w').write(s)
