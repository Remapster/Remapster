import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"deck-ladders","for":["reviewer"],"text":"The line of each of the five door decks has no gap towards the hall, and the ladder up to it is not drawn: there is no symbol for a ladder, and rm-s-stair is for stairs. By the cartographer's door-decks note the ladder stands on the deck's edge beside the wing.","applies_to":{"box":[786,786,1262,1069]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("# Report: 164/4, round r0","# Report: 164/4, round r1")
s=s.replace("## Drawn","In r1 the cartographer redrew the five door decks with their side wings. No stairs of mine touch them, so the decor and the labels stay as they were in r0.\n\n## Drawn",1)
s=s.replace("which is not drawn: there is no symbol for one.","which is not drawn: there is no symbol for one. With the decks' new lines, nothing on the map shows the way up from the hall.")
open(p,'w').write(s)
