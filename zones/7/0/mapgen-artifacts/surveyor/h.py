import json
p="out/handoff.json"; d=json.load(open(p))
for x in d:
    if x["id"]=="one-trim": x["text"]="One trim, land, shows the whole map: both plains, the tunnels between them, and the chasm with its five bridges: (213,204) and (244,251) at 6 yalm, (213,220) and (253,284) at -14, (253,300) at -34. They are thin rock spans, plain floor with solid edges. The chasm under them is a pit, not a way."
    if x["id"]=="ledges-overlap": x["text"]="Along the chasm run narrow ledge ways at different heights. In three short pieces a lower ledge runs under or close below a higher one and does not show: at (215,216) on the east side (upper about 6, lower about -14 yalm), and at (250.5,288) and (254.5,288) on both sides (upper about -14, lower about -34). They are not joined there: a drop of about 20 yalm lies between."
d.append({"id":"level-1","for":["cartographer"],"text":"Level 1 is not a storey. Nearly all its 14 small pieces, about 30 square yalm each, are flat tops and flanks of standing rocks on the plains; the long one at (318,292.8) is a ledge at the foot of Parradamo Tor."})
json.dump(d,open(p,"w"),indent=1)
