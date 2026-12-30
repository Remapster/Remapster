import json
json.dump([
{"id":"F008","reply":"fixed","text":"Gold Street has the type place, on one line, middle at x 1424, baseline at about y 1159. It stands 4 px right of the x you named, to keep it farther from the leader of Carmelide's Jewelry. In a crop of the preview at zoom 6 the letters keep about 4 px from the porch of gold-street-shop-west and about 4 px from wall-17 and wall-18, and touch no line. svgq labels still names these walls and the shop, as its box has room for hanging letters; the note of the label says so.","changed":["place.gold-street"]},
{"id":"F010","reply":"fixed","text":"Added a plain level line on decorations from the corner at (1850, 1574) to (1940, 1574), with an open end. wall-25 and the water are as they were. compose draws it thinner and browner than the bank wall, and it ends without a fade.","changed":["south-bank-east"]}
],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; h=json.load(open(p))
h+=[{"id":"gold-street-letters","for":["reviewer"],"applies_to":{"box":[1336,1126,1504,1168]},"text":"svgq labels reports Gold Street on wall-17 and wall-18 and close to the shop. Only its box touches them; the letters keep about 4 px from every line (F008)."},
{"id":"south-bank-east","for":["reviewer","cartographer"],"applies_to":{"box":[1846,1568,1944,1580]},"text":"The line south-bank-east goes on from the corner of wall-25 as on the game map (F010). The data shows no edge there."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
s=s.replace("round r0\n\nNo findings. Three new remarks, all drawn as asked; the rest of the decor is as it was.","round r1\n\nBoth findings of this round are fixed. The three new remarks were drawn in r0.\n\n## Findings\n- F008: Gold Street has the type of the other streets and squares. Its letters keep about 4 px from the lines above and below.\n- F010: the line of the south bank runs on east of the river's corner to x 1940, as on the game map.")
l=[x for x in s.split('\n') if not x.startswith('- Gold Street has the smallest type')]
s='\n'.join(l).rstrip()+"\n- The line south-bank-east rests on the game map only. It ends without the fade the game map has, and is thinner than the bank wall.\n"
open(p,'w').write(s)
