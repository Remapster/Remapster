import json
def save(p,d): open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id'].startswith('teleport.maw'):
        l['label']['text']='Sauromugue\nChampaign'; l['link']['zone']=120
        l['note']="brief: table of exits, the maw here leads to Sauromugue Champaign (120); the label came over from the original with the name of this map. Place and leader are the original's: on the bare land south-east of the field, so that its leader passes no fort and goes round the tail of the red arrow"
save(p,d)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='exit-names-on-sea']
h+=[
{"id":"exit-names-on-sea","for":["reviewer"],"applies_to":{"box":[120,970,1290,1600]},
 "text":"Three exit names stand on the sea. Rolanberry Fields [S] does so on the game map too. Both Garlaige Citadel [S] names moved so that their map numbers stand clear (#92): Map #2 was crossed by the coast line, Map #1 by the grid line at y 1600. For the eastern one the land has no room for three lines between its arrow, the way to Meriphataud and the coast. Both names now stand left of their arrows, between the grid lines at 1472 and 1600. The eastern arrow is longer, 146 px, so that it ends beside its name; both arrows cross the coast line with the shaft, not the head. svgq labels reports the eastern name as crossing wall-111 and its arrowhead as on the label: that is the empty corner of the text box, the letters are clear in the preview. The two exits are 294 px apart, too far for one shared label (E-05)."},
{"id":"jeuno-banner-gone","for":["reviewer"],"applies_to":{"box":[160,323,512,632]},
 "text":"The banner of Jeuno came over from the original and is taken out: N-16 names Sauromugue Champaign but not its [S] map, and alternates not named leave it out. svgq banner asked for it too."},
{"id":"maw-name","for":["reviewer"],"applies_to":{"box":[1335,1195,1680,1410]},
 "text":"The Cavernous Maw's label came over from the original with the name of this map and a link to zone 98. By the brief it leads to Sauromugue Champaign (120), so its text and link now say that (N-02). Its id, teleport.maw_present_left:98, is unchanged and still has the original's wording."},
{"id":"road-through-gate","for":["reviewer"],"applies_to":{"box":[745,744,796,764]},
 "text":"The road leaves the original's line west of x 794 to pass through the middle of the gate _2q2 (F002). East of there it is unchanged."}]
save(p,h)
save('out/replies.json',[{"id":"F002","reply":"fixed","text":"The road now goes through the middle of the gate _2q2, at y 757, 8 px wide and clear of the ends of wall-121 and wall-124. It is back on its old line at x 794, about 22 px east of the rampart. Its short west end moved down with it.","changed":["road"]}])
open('out/report.md','w').write("""# Decorator, map 98/0, round r0

## Changed

- Ticket #92, map numbers: both Garlaige Citadel [S] names moved. The coast line ran through Map #2, a grid line through Map #1. Both now stand on the sea, left of their arrows, with the number clear and under its name. The eastern arrow is longer, so that it ends beside its name.
- F002: the road bends to go through the middle of the gate in the west rampart.
- The banner of Jeuno, which came over from the original, is out: N-16 gives this map none.
- The Cavernous Maw's label had the name of this map. It now names where the maw leads, Sauromugue Champaign, and links there.

The other two exit names have no map number and stay. Water, landmarks and all other decorations and names are as they were.

## Unsure

- Whether the eastern Garlaige name may stand on the sea with a long arrow. On the land its number has no free place.
- The label of the maw keeps its old id, which still ends in 98.
- Whether the campaign fort's landmark is wanted, as the game map does not show it.
""")
