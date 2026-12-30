import json
json.dump([{"id":"F011","reply":"fixed","text":"One short wall line, wall-54, closes the gap: from wall-48's tip at (664, 878) by (662, 882) to wall-tbc40b's corner at (660, 886), ending on both. In stops.geojson this is the only unseen wall between the crevasses with ground right behind it, so the other gaps stay open.","changed":["wall-54"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='crevasses': e['text']=e['text'].replace("People walk between them;","People walk between them, except at (662, 882), where wall-54 is a cliff that joins two pits;")
json.dump(h,open('out/handoff.json','w'),indent=2)
p='out/report.md';s=open(p).read()
s=s.replace("round r0\n","round r1\n",1).replace("## Beyond the findings","- F011 (r1): a short wall line, wall-54, closes the gap between two pits at (662, 882). The snow drops there from about 19 to 11 yalm, and people are stopped from both sides.\n\n## Beyond the findings",1).replace("Four findings were open; all four are fixed.","Four findings were open in r0 and one in r1; all are fixed.").replace("- F008: the cliff over the east tunnel is one line, from (1367, 959) round to (1344, 983). wall-34 is now part of wall-33.\n\n","- F008: the cliff over the east tunnel is one line, from (1367, 959) round to (1344, 983). wall-34 is now part of wall-33.\n").replace("and the ways between them stay open.","and the ways between them stay open, but for the cliff of F011.")
open(p,'w').write(s)
