import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='stream-openings')
a="The south pit stops short of the south wall, with a narrow strip of rock between."
assert a in e['text']
e['text']=e['text'].replace(a,"The south pit's rim is the hall's south wall from (1716, 1002) to (1740, 1002): wall-t62aa1 and wall-14 end on it, and no floor is left behind it (remark pit-meets-wall). The walkable data shows floor there; it is a steep bank. The only way past is between the two pits.")
e['applies_to']['box']=[1694,898,1766,1024]
h.append({"id":"hall-rocks","for":["decorator","reviewer"],"applies_to":{"box":[1348,976,1469,1071]},"text":"Four free-standing rocks in the hall's bend, 5 to 7 yalms high, now have a closed outline with bare paper inside (wall-15 to wall-18), by the rule of 2026-12-30 in W-08. The game map leaves them out. They are no pits and no pools: no fill, no water. Smaller rocks of about 9 px or less, as at (1395, 928), (1421, 1120) and (882, 1056), are left out."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','a').write('''
# Run of 2026-12-31, round 0 (regeneration ticket, opened by hand)

- Remark pit-meets-wall: done. The hall's south wall now ends on the rim of the south pit at (1716, 1002) and (1740, 1002), and the floor behind the rim is gone. The rim did not move. `wall-t62aa1` is the wall west of the pit, the new `wall-14` the part east of it.
- Ticket, sides of the ways past the exits (E-02): nothing to change in the drawing. No way has a `data-covered` mark, and the preview shows the sides solid at the exit to Eastern Altepa Desert and at the six passages.
- Not in the ticket or a remark: four large free-standing rocks in the hall's bend now have an outline with bare paper inside (`wall-15` to `wall-18`), near (1363, 1023), (1429, 986), (1454, 1023) and (1387, 1062). Dungeon page, W-08, asks for it since 2026-12-30, also where the game map leaves them out. This settles the doubt about the rocks in the first report. They are 20 to 26 px across and rise 5 to 7 yalms.
- Everything else is as it was. The checks still name door _4t2, which is the giant shell, and 12 drops of up to 1.7 yalms with no line. The drops were not looked at one by one; the tallest are at the edges of mushroom caps.

Unsure:
- The rocks' outlines follow the foot of the steep part in the height map, and may be off by 1 or 2 px.
- Rocks of about 9 px, just under the 10 px of the rule, are left out: (1395, 928), (1421, 1120), (882, 1056).
''')
