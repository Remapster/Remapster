import json
ops=[{"op":"cut","above":3,"why":"ceilings, vaults and door heads over the halls and corridors"}]
def n(b,h,w): ops.append({"op":"notfloor","box":b,"h":h,"why":w})
n([264,272,294,318],[-96,-73],"middle hall: outer rim of the roof at -74, 26 yalms over the floor, and tops of wall and door ornaments; no way up")
for b in ([202.5,274.5,243.5,317],[266.5,210.5,311.5,251.5]):
    n(b,[-105,-85],"diamond hall: tops of door frames, the lamp under the ceiling and the flat strip behind the end wall; floor is at -110")
n([209,312.5,237,316.5],[-90.5,-89.5],"flat strip behind the south wall of the west diamond hall, 20 yalms up, nothing drawn on it")
n([304.5,217.5,309,244.5],[-90.5,-89.5],"flat strip behind the east wall of the north diamond hall, 20 yalms up, nothing drawn on it")
n([178.5,277.5,181.2,280.5],[-87,-85],"crumb over the door to map 13, 14 yalms over the floor")
n([301.5,186,304.5,188.7],[-87,-85],"crumb over the door to map 12, 14 yalms over the floor")
w="end of a low stone bench of the middle hall that runs on behind the wall, where nobody gets"
for b in ([257,273.4,265.5,276.6],[289.4,265,292.5,273.4],[290.3,287,292.6,293],[288.7,291.4,293,298.6],[265,291.4,269.3,298.6],[265.8,297,267.7,302.8],[265.8,316.5,268.6,325],[292.6,313.4,301,316.6]):
    n(b,[-99.5,-98.5],w)
json.dump({"format":"remapster-trim/2","trims":[{"name":"halls","why":"the three halls and their corridors, with the ceilings gone","target":[{"source":"main","level":0}],"ops":ops}]},open("out/trim.json","w"),indent=1)
