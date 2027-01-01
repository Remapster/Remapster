import json
p='out/handoff.json'; h=[x for x in json.load(open(p)) if x['id']!='indoor-flight']
h.append({"id":"square-leader","for":["reviewer"],"applies_to":{"box":[995,655,1140,812]},
"text":"The leader of Holy Owen's Square goes out between the end of the hedge and the corner of the street's wall, about 1 px from the hedge's line and 4 px from the corner, and crosses only the wall. It slants past that wall for about 25 px, which svgq leaders still reports. Steeper it would run along the tower's outer ring, flatter along the hedge."})
h.append({"id":"auction-dot","for":["reviewer"],"applies_to":{"box":[1065,930,1102,972]},
"text":"The dot of the Lower Auction House at (1087,952) is inside its strip, in the wider south end. svgq leaders calls it outside auction.forecourt only because that line is open and the check closes it with a straight line."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F033","reply":"fixed","text":"The flight in the passage down to the Tenshodo hall is drawn: six treads, 5 px apart, from side to side of the passage, from about (1282,913) to (1270,934), where the texture and the height map show it. The stairs inside the hall stay out. The handoff indoor-flight is gone.","changed":["stairs.tenshodo"]},
{"id":"F035","reply":"fixed","text":"The dot of Holy Owen's Square is at (1134,806), in the open square with at least 21 px free all round; its leader no longer crosses the hedge, only the street's wall, but still slants past that wall for about 25 px. The dot of the Lower Auction House is at (1087,952), in the wider end of its strip, with about 9 px free; its leader now slants up to the level part. Both names stay where they were.","changed":["place.holy-owens-square","shop.auction-house"]}],open('out/replies.json','w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r('regeneration run, r0','regeneration run, r1')
r('## Changed in this run\n','''## Findings
- F033: fixed. The flight down to the Tenshodo hall is drawn, six treads.
- F035: fixed. The dot of Holy Owen's Square is at (1134,806), that of the Lower Auction House at (1087,952). The names did not move.

## Changed in this run
''')
r('decor.svg is unchanged.\n','In decor.svg only the new flight was added.\n')
r('the leader runs level at y 930, clear of the Chamber, and ends inside the strip at (1097,930)','the leader runs level at y 930, clear of the Chamber, then slants down and ends inside the strip at (1087,952)')
r('nine flights','ten flights')
r("crosses the counter, and the leader of Holy Owen's Square crosses the hedge and the wall.","crosses the counter.")
s=s.rstrip()+"\n- The leader of Holy Owen's Square goes through the narrow gap between the hedge's end and the corner of the wall, about 1 px from the hedge's line.\n"
open(p,'w').write(s)
