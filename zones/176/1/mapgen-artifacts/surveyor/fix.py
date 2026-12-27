import json
p='out/handoff.json'; d=json.load(open(p))
for r in d:
    if r['id']=='green-pits':
        r['text']="The game map fills three hollows with green or dark green: 256-268, 222-240, and the two in the south chamber, 307-322, 380-405 and 319-332, 379-398. The brief lists water in or beside the first and the chamber's and says the game map shows none there; that looks wrong. My pictures show only their bare rock bottoms, at about -15.5 and -26, which players do not reach, and no water surface. Decide the water from the game map."
    if r['id']=='not-on-game-map':
        r['text']="The game map leaves out ways that are reached floor and show in the trim caves: the whole way north to Norg, from about 256,190 up to 144,8, with its short dead end at 196,135; the tunnel from 320,335 down to the raised walkway of the south chamber at 325,362; and the tunnel from that walkway south to map 176/5 at 320,440."
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read().replace('tints two hollows green','fills three hollows with green')
open('out/report.md','w').write(r)
