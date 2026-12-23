import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='upper-river-bridge']
h.append({"id":"upper-river-bridge","for":["cartographer","reviewer"],"text":"Note upper-river-bridge: the upper bridge over the Blacktea River (mesh 0:177 wi_bri08h, deck at 12 yalm) is now kept in both layers and has wall lines along both sides. An earlier hand-on that the data has only water here is out of date: draw the bridge from bank to bank. It is no walkable floor, since nobody reaches it, so the floor data and the reach check do not have it. The game's map draws it about 1 map unit further south than the model. The land at both its ends is cut away in the pictures: white there is land, not water.","applies_to":{"box":[278,144,298,151]}})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/notes.md'; s=open(p).read()
s=s.replace("No notes for the surveyor and no open findings.","- `upper-river-bridge`: followed. Mesh 0:177 (wi_bri08h) is kept in both layers, so the cut no longer takes the upper bridge over the Blacktea River. No walkable floor lies under it, and the cover did not change.\n\nNo open findings.")
s=s.rstrip()+"\n- The game's map draws the upper river bridge about 1 map unit further south than the model has it.\n"
open(p,'w').write(s)
