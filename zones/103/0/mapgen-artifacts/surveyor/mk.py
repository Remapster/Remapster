import json
caps=[([52.6,243.8,59,248.1],[11,28]),([159.9,285,164.3,290.8],[4,19]),([370.3,299.3,373.6,304.1],[11.3,22]),([355.4,290.3,360.1,293.6],[11.3,22]),([91.3,218.5,96.1,221.7],[19.2,30]),([106.4,195.3,109.8,200.1],[27.2,38])]
tun=[([90.5,195.5,109.6,221.6],"tunnel between the northwest dunes and the west beach"),([355.5,290.5,373.5,309.3],"tunnel between the southeast dunes and the Konschtat way"),([52.6,243.8,69.3,253.4],"tunnel from the west beach to Gustav Tunnel"),([290.3,290.7,303.7,299.4],"tunnel stub east of Siren Sands"),([152.2,282.7,164.2,291.4],"tunnel stub west of Whitebone Sands")]
ops=[{"op":"drop","names":["_kin_*"],"why":"palms, mangroves and shrubs: their crowns hide the sand; no floor on them"}]
ops+=[{"op":"notfloor","box":b,"h":h,"why":"grass hilltop over a tunnel mouth, up a cliff nobody climbs"} for b,h in caps]
ops+=[{"op":"cut","above":3,"box":b,"why":"roof and hill over the "+w} for b,w in tun]
json.dump({"format":"remapster-trim/2","trims":[{"name":"dunes","why":"the whole zone in the open, with its tunnels opened from above","target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
