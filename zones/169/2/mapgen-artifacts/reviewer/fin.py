import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is dry again: no pond, pit or shore line is left, and the eight sunken floors of the two round halls and the five channel ends are plain floor, with all four kerb gaps open. The corridor under the long stairs and the four red arrows of the last run are still there. Nothing is wrong for a role; one low blemish of tone goes to compose."
d['remarks']={"cartographer:canal-is-dry":"followed","decorator:canal-is-dry":"followed"}
d['new']=[{"role":"compose","cell":"H-7/b2","box":[995,859,1001,869],"ids":["ledge-t29941.1","ledge-1"],"severity":"low","category":"correctness",
"title":"Three channel ends are paler than the channel, though they lie deeper",
"text":"The end of the north channel, between ledge-t29941.1 and ledge-1, lies about 2 yalms deeper than the channel bed beside it (handoff channel-end-1), but its floor is paler: about (231, 203, 148) against (221, 192, 138) in the channel on the finished map. Lower floor should not be lighter than the floor beside it (H-01), and a patch this small, about 15 square yalms, has no tone of its own (H-04). Right: the same tone as the channel. Perhaps the small patch gets the main floor's tone; I have not checked how compose decides. The ends at (800, 1126) and (1120, 1114) already have nearly the channel's tone. Also in: I-7 at (1120, 921), G-10 at (922, 1312)."}]
json.dump(d,open(p,'w'),indent=1)
