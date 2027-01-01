import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='little-to-add': e['text']=e['text'].replace('only the red arrow at the cliff','only the red two-way arrow at the cliff')
h=[e for e in h if e['id']!='cliff-arrow']
h.append({"id":"cliff-climb","for":["reviewer"],"applies_to":{"box":[990,1064,1122,1112]},
"text":"The one-way arrow drop.ledge-1 is now the two-way arrow climb.ledge-1, for ticket-2026-12-31 (E-09, T-03). It replaces what F001 asked for. Seen in 3D here: one ivy strand, fixed on the top edge of ledge-1 and hanging to near the foot; the surveyor names its mesh climbivy. Not seen: 270/1 is not in this folder and mg view refuses it, so that its climbs have the same strand and two-way arrows is taken from the remark. No data here proves that players climb it both ways. Please compare with 270/1 if you can. 271/12 is not in this folder either: F001 says its drop.west-pocket and drop.south have the same rope and one-way arrows, so they need the same change in that map's own run."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
