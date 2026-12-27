import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pillars':
        e['text']="The 15 small closed outlines in the caverns are rock pillars of 18 to 28 square yalms that reach the ceiling, not holes: each was looked at from the cavern floor. The game map leaves them out. The hole at (1192, 741) is not one of them, see shaft."
h=[e for e in h if e['id'] not in('shaft','west-slope')]+[
 {"id":"shaft","for":["decorator","reviewer"],"text":"An open round shaft, about 5 px across, in the floor of the north-east cavern. People can drop through it to a tunnel with rail tracks about 20 yalms below, on map 196/16. The game map does not show it.","applies_to":{"box":[1188,737,1197,746]}},
 {"id":"west-slope","for":["decorator","reviewer"],"text":"Steep rock between the hall's west wall and the west deck, closed off by the deck's railing and ledge. Nobody walks there.","applies_to":{"box":[934,904,948,929]},"meant":True}]
json.dump(h,open(p,'w'),indent=1)
json.dump([
 {"id":"F001","reply":"fixed","text":"You are right: mg view shows an open shaft with tracks below. It is now a closed natural outline at x 1190-1195, y 739-744 with data-hole=\"1\", taken out of floor-1, and compose fills it. My handoff had called it a pillar; that is corrected. I looked at the other 15 outlines from the cavern floor: all are solid pillars.","changed":["wall-17","floor-1"]},
 {"id":"F002","reply":"fixed","text":"A built ledge now runs down x 947 from the bend of ledge-tf9cc5 at (947, 904) to the south wall at (947, 928). The rock west of it stays natural ground, closed off by that ledge; the walls round it are as they were.","changed":["ledge-4"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("round r0","round r1").replace("There was no feedback and there were no findings.\n","""## This round
- F001, fixed: the open shaft in the north-east cavern at (1192, 741) is drawn as a hole. In r0 it was left out as a small pillar, which was wrong. The other 15 outlines were looked at one by one and are solid pillars.
- F002, fixed: the west deck has a ledge along its west side, where its railing stands.
- brief.md changed only by handoffs of this role, which asked for nothing new.
""")
open(p,'w').write(s)
