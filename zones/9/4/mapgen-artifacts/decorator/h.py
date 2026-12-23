import json
p='out/handoff.json'; d=json.load(open(p))
d[0]['text']="The game's map draws no lift marks and prints no names. The inset squares and the small circle are added so a player can tell the five lifts from plain rooms; the word Lift comes from the brief. The leader of lift.hall crosses three lines: the shaft's wall and the platform's edge, both the lift's own, and the hall's wall. The leaders report flags it."
json.dump(d,open(p,'w'),indent=1)
p='out/notes.md'; s=open(p).read()
s=s.replace("map 9/4, round 1","map 9/4, round 2").replace("- No notes or findings to answer. No water","- F001: the lift in the round hall now has its label, with a leader from the north-west. No people's notes. No water").replace('"Lift" beside the four that stand in square rooms.','"Lift" as the name of each.').replace("- The lift in the hall has no label; its mark differs from the others (a circle, to fit its round shaft).","- The leader of the hall's lift crosses three lines (shaft, platform edge, hall wall). Its mark is a circle, to fit its round shaft.")
open(p,'w').write(s)
