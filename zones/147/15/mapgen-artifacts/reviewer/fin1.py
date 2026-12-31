import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"M-7":"crossing and chambers as before, all doors open; the hole stays clear of them",
"N-7":"chamber and bend are whole and open; clean",
"M-8":"both walls of the way now reach the hole's rim; dot, red arrow and hole keep clear of each other. svgq's leader flag is expected, the leader is one straight line",
"N-8":"the bend goes on to the exit way without a gap; clean"})
d['summary']="Two groups of tunnels and chambers, true to the data and as the game map composes them, with all ways open. The burnt hole and the one shared name are as the remarks ask, both ways now run into the hole, and all three one-way mouths have their red arrow. Nothing is left open."
d['changes']=[
{"id":"F004","status":"fixed","why":"a small red arrow stands in the mouth of the passage to 147/1 and points out along the way, clear of both walls. It is no duplicate of F002: that one is about exit z434 in L-8 with its brown arrow, this one about the passage at the other end of the tunnel, and F002 is still fixed"},
{"id":"F005","status":"fixed","why":"both ways now run into the burnt hole; only a trace of the fade shows in the last few px at the rim in M-8, and nothing of the longer floors shows beyond the hole"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
