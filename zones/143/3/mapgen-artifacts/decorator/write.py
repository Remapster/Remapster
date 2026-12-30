import json
r=[{"id":"F008","reply":"fixed","text":"one-way.waughroon-south points north, K 0.3, in the middle of the tunnel. It stands about 11 px farther north than you gave: the stencil's arrow fills only part of its box, so at K 0.3 it is about 15 px long, not 33. At (1120, 1195) it would run from y 1200 to y 1185 and stop short of the step. Its anchor is now on ledge-27 at (1119.5, 1184): the tail starts at y 1189 on the side of the exit, the head ends at y 1174, so it crosses the step and one arrow serves both. No brown arrow; the name and the arrow of the east way are unchanged.","changed":["one-way.waughroon-south"]},
{"id":"F010","reply":"fixed","text":"one-way.zeruhn-boat points west along the southern rail, on the water, with the numbers you gave. It runs from x 1035 to x 1020, as the arrow is shorter than its box. At normal size it is clear of the platform, the bridge and the south bank. The name and its leader are untouched.","changed":["one-way.zeruhn-boat"]}]
json.dump(r,open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='one-arrow-two-exits':
        e['text']="The ways to Waughroon Shrine (east at (1020, 1312), south at (1121, 1206)) are 146 px apart and share one name (E-05). The brown arrow belongs to the east way. People only arrive by the south way, so it has no brown arrow but the red one-way arrow (E-09, F008)."
h.append({"id":"south-arrow-on-step","for":["reviewer"],"applies_to":{"box":[1112,1172,1128,1208]},"text":"The red arrow of the south way crosses the step ledge-27 on purpose, about 17 px north of the exit line at y 1206: one arrow for the step and for the exit's mouth (F008). At K 0.3, the smallest size of L-06, it keeps about 1.5 to 2 px free to the walls."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
old="- The south exit has no arrow of its own, as a label holds only one.\n"
assert old in s
s=s.replace(old,"").replace("Round r1 is at the end.","The later rounds are at the end.")
s=s.rstrip()+"""

## Run of 2026-12-30, round r0

For the regeneration ticket (#177): red one-way arrows, E-09.

- **F008**: the south way from Waughroon Shrine, where people only arrive, has the red arrow, pointing north. It crosses the step in the tunnel (ledge-27), about 11 px farther north than the finding gave, because the arrow is shorter than its box and would have stopped short of the step. One arrow serves the step and the exit.
- **F010**: the boat to Zeruhn Mines, which only leaves, has a small red arrow on the water, pointing west along its rail.
- Nothing else changed. The other maps of the ticket (147/15, 167/16) are not in this sandbox.

Unsure: the south arrow stands about 17 px inside the exit line, not on it. A second arrow at the line itself would crowd the narrow tunnel.
"""
open(p,'w').write(s)
