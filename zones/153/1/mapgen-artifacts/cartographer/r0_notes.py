import json
h=json.load(open('out/handoff.json',encoding='utf-8'))
def e(i,box,t,meant=True):
    h.append({"id":i,"for":["decorator","reviewer"],"text":t,"applies_to":{"box":box},"meant":meant})
e("passage-drop-west",[494,770,538,834],"The tunnel from map 153/2 has a face too steep to climb, about 4 to 5 yalm high; ledge-7 is its top edge. The south side is the high one: people slide down to the north into the pool and cannot get back up. The brief marks this passage as arrive only. It needs the red one-way arrow, pointing north, small, as the tunnel is about 28 px wide. svgq.py reach calls the tunnel floor below the ledge an island, as only the pool lies before it; that is meant.")
e("passage-drop-south",[830,1132,888,1170],"The same in the tunnel from map 153/2 at the south hall: ledge-8 is the top edge of the steep face. The west side is the high one: people slide down to the east into the pool. It needs the red one-way arrow, pointing east. The island svgq.py reach names here is meant.")
h.append({"id":"burrow-chamber-gap","for":["reviewer"],"text":"The west wall of the east chamber (wall-45) stands 5 to 6 px east of the edge of the data, on purpose: remark burrow-and-chamber-gap. A narrow rim of raised rock in the data is left out there.","applies_to":{"box":[1336,1256,1366,1324]}})
json.dump(h,open('out/handoff.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"floor-1 now has the same points as ledge-t7ab76 and ledge-t12a06 along their whole length, and leaves them only at their free ends, where the bank is open to the land. The bank lines did not move. Looked at in the preview: no sliver and no scrap is left on either island.","changed":["floor-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# The Boyahda Tree, map 153/1: cartographer, round r0

A run for a regeneration ticket. I went on from the drawing as it is on master; the changed floor-5 is untouched.

## Remarks and findings
- **burrow-and-chamber-gap** (done): the west wall of the east chamber (wall-45) and its floor (floor-3) now run over (1352,1274), (1350,1290) and (1353,1305). The end of the burrow (wall-46) stays. The middles of the two lines are 10 px apart at the narrowest point.
- **F002** (fixed): the floor's edge has the same points as the bank lines of both islands.

## Also changed
- A ledge across each of the two tunnels from map 153/2, at 512,816 (ledge-7) and 848,1152 (ledge-8). The step data and the height map show a face there of about 4 to 5 yalm, too steep to climb, and the brief marks both passages as arrive only. Both need a red one-way arrow, which is the decorator's; the handoff says so.

## Left as it was
- F001, the pool edge at the west tunnel mouth, is the decorator's. I did not move the floor there.
- All other walls, ledges and floors.

## Checks
- `svgq.py reach`: both exits reachable, floor at all three passages. It names two islands, the tunnel floors between the new ledges and the pools. Both are meant.
- `svgq.py lint`: 11 loose ends, the free ends of platform lips and island banks, as in the last run.
- `measure.py drops`: 55 drops beside walked floor with no line. I did not look at each in this round.

## Unsure
- The two new drops are measured from the data, not tried in the game.
- Still open from the last run: whether the feet of the great trees should be outlined, as the game map draws no tree, and whether people can get up the rock banks that are left out.
''')
