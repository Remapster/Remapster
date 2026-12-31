import json
d={"format":"remapster-review-delta/1",
"summary":"The way from the Yuhtunga Jungle exit through the hall to the passage in the south-east is open and easy to follow. The wide rock shelves in the corners of the east tunnel now have their ledges, and the tunnel stays wide open between them. Only small blotches of tone near the passage are left.",
"remarks":{},
"coverage":{
"J-9":"ledge-4 and ledge-5 lie on the shelf edges of the height map and leave the middle open; their free ends are where the shelf gets narrow or a slope leads up",
"K-9":"clear; the end of ledge-4 tapers out just at the cell's edge",
"I-10":"unchanged and clear, the way is open at door _5p2, which has no gate in the geometry",
"J-10":"ledge-3 and ledge-6 lie on the shelf edges, the middle is open; no red arrow is right, as a smooth slope leads up beside ledge-6",
"L-10":"walls whole, way open; the blotches of F002 are still there"},
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"ledge-3 to ledge-6 follow the shelf edges in the height map. The free ends that lint names are meant: ledge-3 and ledge-4 end where the shelf is down to about 10 px, ledge-5 and ledge-6 beside a slope that I measured as smooth, from (1300,1147) to (1285,1135) and from (1250,1290) to (1275,1296)."},
{"id":"F002","status":"open","why":"The map is unchanged here: the small spots of the other tone at about (1507,1281), (1525,1280) and (1533,1262) are still there. It is for compose and holds nothing up."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index('# Review'); b=s.index('## Routes')
s="""# Review r1 of 205/17 (regeneration ticket)

No new findings. F001 (rock shelves without a ledge in J-9 and J-10) is fixed. F002 (small blotches of tone in L-10, low, for compose) is still open. The change of the ticket, `west-hollow-pit`, is in the map as asked.

"""+s[b:]
s=s.replace("open all the way. The map does not show the rock shelves in the corners of J-9 and J-10; raised.","open all the way. Walked again in r1: the four new ledges in the corners of J-9 and J-10 read as edges beside the way, and the middle stays wide open.")
i=s.index('- **The shelves in J-9'); j=s.index('- **The narrow gap')
s=s[:i]+"""- **The ledges in J-9 and J-10.** They come from the height map and the rule on shelves wider than 10 px (W-05); the game map draws plain floor. The two at the outer corners (ledge-5, ledge-6) stand on steps of only 1.3 to 1.7 yalm, so an editor may find them too much.
- **No arrow at ledge-6.** The data lists drops there with no way back up nearby. The height map has a smooth slope up to the shelf beside the ledge's open end, so I agree with the decorator. Nobody has tried it in the game.
"""+s[j:]
open(p,'w').write(s)
