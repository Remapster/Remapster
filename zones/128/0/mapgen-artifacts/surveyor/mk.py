import json
B=lambda b,h,w:{"op":"notfloor","box":b,"h":h,"why":w}
hill="cliffs and hilltops round the valley, above the cliff foot at 2.5 yalms: nobody can reach them"
ops=[B([192,224,247,244],[2.5,30],hill),
B([252,224,320,244],[2.5,30],hill),
B([247,224,252,229],[2.5,30],hill),
B([247,229,252,234.5],[4.5,30],"cliff over the north cave; its floor and the sand ramp up to it reach 4.3 yalms"),
B([203.5,244,320,252],[2.5,30],hill),
B([192,252,320,276.5],[2.5,30],hill),
B([192,276.5,244,288],[2.5,30],hill),
B([249,276.5,308,288],[2.5,30],hill),
B([244,283,249,288],[2.5,30],hill),
B([244,276.5,249,283],[4.5,30],"cliff over the south cave; its floor and the sand ramp up to it reach 4.3 yalms"),
B([316,276.5,320,288],[2.5,30],hill),
B([192,244,199.5,252],[10.4,30],"hilltop over the west tunnel, whose own floor lies at 5 to 10 yalms"),
B([199.5,244,203.5,252],[6.5,30],"cliffs beside the west tunnel's mouth; the sand slope there climbs to 5.7 yalms"),
B([308,280.5,316,288],[10.4,30],"hilltop over the south-east tunnel, whose own floor lies at 5 to 10 yalms"),
B([308,276.5,316,280.5],[6.5,30],"cliffs beside the south-east tunnel's mouth; the sand slope there climbs to 5.7 yalms"),
{"op":"cut","above":2.5,"box":[145,240,192,270],"why":"ceiling of the west tunnel"},
{"op":"cut","above":2.5,"box":[192,244,203.5,252],"why":"the hill over the inner end of the west tunnel"},
{"op":"cut","above":2.5,"box":[258,288,320,318],"why":"ceiling of the south-east tunnel"},
{"op":"cut","above":2.5,"box":[308,276.5,316,288],"why":"the hill over the inner end of the south-east tunnel"},
{"op":"cut","above":1.5,"box":[248.4,229,251.8,232.7],"why":"roof of the short cave in the north cliff"},
{"op":"cut","above":1.5,"box":[244.2,279.3,247.6,283],"why":"roof of the short cave in the south cliff"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"valley","why":"the valley floor and the two tunnels that lead to it","target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
