import json
p='out/report.md'; s=open(p).read()
s=s.replace("- `doors` names _22i, which lies in the floor and is no opening.","- `doors` says \"no line\" at _22g and _22h: the openings are there. The line ends stand 10 px apart, which leaves 7 px clear between the 3 px lines, for doors of 6.4 px. With ends 8 px apart the check passes, but only 5 px stay clear. _22i lies in the floor and is no opening.")
open(p,'w').write(s)
p='out/handoff.json'; H=json.load(open(p))
H.append({"id":"door-openings","for":["reviewer"],"text":"All doorways have their line ends 10 px apart, which leaves 7 px clear between the 3 px lines, for doors of 6.4 px. The doors check says 'no line' at _22g and _22h because of that; both are open. _22i is a lid in the floor.","applies_to":{"box":[1016,890,1032,964]}})
json.dump(H,open(p,'w'),indent=1)
