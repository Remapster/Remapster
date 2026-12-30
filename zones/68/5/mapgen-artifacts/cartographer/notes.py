import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='mound':
        e['text']=("A mossy bank, up to 4 yalm high, lies in the inner corner of the west cavern. ledge-1 is its steep lower edge, 1.5 to 2 yalm high, from the north round to the cave wall in the south. It ends open in the north-west on purpose: there the bank is a gentle slope that people walk up. ledge-2 is the second step on top, 1.1 to 1.8 yalm high. It starts at the cave wall at (815, 1059) and ends open at (834, 1069) on purpose: south of there a gentle slope leads up to the top.")
    if e['id']=='ramps':
        e['text']+=" Each ends in an upright step down into the cavern: see passage-mouths."
h.append({"id":"passage-mouths","for":["decorator","reviewer"],"text":
"A ledge crosses the mouth of each of the four ramps on purpose: ledge-3 at (832, 922), ledge-4 at (901, 1056), ledge-5 at (1152, 1125) and ledge-6 at (1083, 1056). The ramp ends about 1.4 yalm above the cavern floor, over an upright face, so people come down there and cannot get back up. Each is a drop that works one way (E-09), from the ramp into the cavern: south at ledge-3, west at ledge-4, north at ledge-5, east at ledge-6. The ways themselves stay open to the other maps. The remark passage-mouth-steps names the first three; ledge-6 is mine, by W-05, as the same piece of the cave with the same step stands there. Nobody tried ledge-4, ledge-5 and ledge-6 in the game."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":
"Drawn: ledge-2, one plain line along the steep part of the upper step. Measured again px by px, the finding is right: the step is 1.1 to 1.8 yalm high within 1 to 2 px. Two ends differ a little from the finding. In the west the step is still 1.7 yalm high at (816, 1056), right at the cave wall, so the line starts on that wall at (815, 1059) instead of at (818, 1053). In the south the step is still about 1.1 yalm high at y 1066 and falls to about half a yalm at y 1069, so the line ends open at (834, 1069) instead of at (836, 1064). South of there the slope is gentle. ledge-1 is unchanged, and the handoff mound now describes both lines.",
"changed":["ledge-2"]}],open('out/replies.json','w'),indent=2)
