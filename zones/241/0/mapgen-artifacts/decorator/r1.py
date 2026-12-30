import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id']!='farm-field-tries']
d.append({"id":"farm-field-tries","for":["cartographer","reviewer"],"text":"To the open question in farm-field: the remark farm-stairs-arrow has tries in the game. From the deck nobody got down to the field, 0 of 17 over the whole width of the stairs; from the field up to the deck it worked 17 of 17 times. So the stairs are no way into the field, which fits the paler lines. The remark does not say whether the field has another way in, or how the tester got there. The arrow stays, as the remark asks, though it starts on ground drawn as out of reach.","applies_to":{"box":[916,714,1101,976]}})
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
p='out/report.md'; s=open(p).read()
new='''# Decorator, Windurst Woods, r1

No findings and no new remarks. The floorplan changed in two places; decor.svg and labels.json are as after r0.

- The banks round the Manustery are bare paper now. The gold building covers the stretch where the floor's edge has no line (manustery-bank), and the canal and the slope lines of Bomingo Round still meet the bank.
- The farm field's bank and rock have paler lines. The water, its edges and the stairs still fit them.

Unsure: the field is drawn as out of reach, and the arrow of farm-stairs-arrow starts there. The remark's tries show that nobody gets down the stairs, but not whether there is another way into the field. An editor can tell; it is in handoff.json (farm-field-tries).

# From r0, still so
'''
s=new+s.split('\n',1)[1]
open(p,'w').write(s)
