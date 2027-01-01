import json
p='out/report.md'; s=open(p).read()
a=s.index('No open findings.'); b=s.index('**Drawn.**')
s=s[:a]+"""No open findings. One new remark, which is also the ticket; the decor and all other labels are as they were.

**Changed**
- dynamis-name: "Dynamis - Bastok" stands east of the Mog Court, above the arrow to the Residential Area. Its leader starts at 1415,1042 and crosses the court's east wall once. The court has no room for the name.
- dynamis-name: "Dynamis - Bastok [D]" stands on two lines on the square north of the hourglass, with a short leader. The dot is at 1124,1208, 8 px east of the given spot, to keep clear of the steps.

**Kept from the last run**
- auction-gold-to-wall: the gold of the South Auction House lies on the terrace wall in the north, west and east, down to y 1002.
- auction-dot-inside: the leader's dot is at 1064,988.
- The gold north of Ore Street leaves out the stairwell, x 1179 to 1214 and y 742 to 794, with six treads on its stair.

"""+s[b:]
k='**Unsure of**\n'; assert k in s
s=s.replace(k,k+'- "Dynamis - Bastok" stands outside the court, close above the Residential Area arrow. Only its leader shows that it belongs inside.\n')
k="near where it prints them."; assert k in s
s=s.replace(k,k+" The two Dynamis names are not on it; they come from the remark.")
open(p,'w').write(s)
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id']!='dynamis-names']+[{"applies_to":{"box":[1030,1000,1682,1215]},"for":["reviewer"],"id":"dynamis-names","text":"The two Dynamis names are not on the game map; the remark dynamis-name asks for them. Dynamis - Bastok stands outside the Mog Court, as the court is too narrow for it, and its leader crosses the court's east wall once. The dot of Dynamis - Bastok [D] is 8 px east of the hourglass, to keep clear of the steps."}]
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
