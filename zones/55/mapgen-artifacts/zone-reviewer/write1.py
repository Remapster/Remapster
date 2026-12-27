import json
C={
"F001":"The way narrows to x 1375 to 1387 and lines up with the gap on 55/2, at the same width.",
"F002":"The mouth is y 865 to 878 and lines up with the gap between the rocks on 55/8, at the same width.",
"F003":"The open floor is gone and the rock is one closed outline, at the same place and about the same size as on 55/2. Its shape is a little more pointed, but no way shows on either map.",
"F004":"The low shore is closed by a wall at about y 1298 and no longer looks like a way to 55/4.",
"F005":"All four wrecks have one line across at the stern deck, open at the stairs, as on 55/4.",
"F006":"The lines along the sides are gone; one line crosses at the stern stairs, open there, and both gangways are open.",
"F007":"The lines along the sides are gone; one line across is left, open at the stairs.",
"F008":"Both wrecks have one line across, open at the stairs, and none along the sides. The line has a slight bend, which is no matter.",
"F009":"The lines along the sides are gone; one line across is left, at the same place in the ship as on the other maps.",
"F010":"Both hatches are gone. The short flight that the decorator asks about is a new finding.",
"F011":"Both strips are dashed, as on 55/9 and 55/2.","F012":"The strip is dashed, as on 55/6.","F013":"The strip is dashed, as on 55/8.",
"F014":"Both strips are dashed, as on 55/7 and 55/9.","F015":"Both strips are dashed, as on 55/10 and 55/6."}
w=" The last step at the stern is only about 1.3 yalms high (9.75 to 11.05), the same on every wreck, and no other wreck has a line or stairs there, but for the short flight on 55/6 and 55/7. One drawing for one landmark: "
N=[dict(map="55/7",role="cartographer",cell="F-10/c4",box=[738,1311,758,1346],ids=["ledge-4","ledge-5"],severity="low",category="design",title="A second line across the wreck, on this map only",
text="ledge-4 and ledge-5 are new and cross the ship near its stern end."+w+"leave these two out and keep ledge-3 as the one line across."),
dict(map="55/7",role="decorator",cell="F-10/c4",box=[744,1321,755,1332],ids=["stair.wreck-10","stair.wreck-11"],severity="low",category="design",title="A short flight at the wreck's stern end that the other wrecks do not have",
text="stair.wreck-10 and stair.wreck-11 are new. Only 55/6 has such a flight too."+w+"leave these two out."),
dict(map="55/6",role="decorator",cell="H-11/a3",box=[963,1390,974,1401],ids=["stair-10","stair-11"],severity="low",category="design",title="A short flight at the wreck's stern end that the other wrecks do not have",
text="The answer to the decorator's question on F010: only 55/7 has this short flight too."+w+"take out stair-10 and stair-11.")]
for n in N:
    b=n['box'];x=(b[0]+b[2])/2-64;y=(b[1]+b[3])/2-64
    n['cell']=f"{'ABCDEFGHIJKLMNO'[int(x//128)]}-{int(y//128)+1}/{'abcd'[int(x%128//32)]}{int(y%128//32)+1}"
    s=open(f"maps/{n['map'][3:]}/drawing.svg").read()+open(f"maps/{n['map'][3:]}/decor.svg").read()
    for i in n['ids']: assert f'id="{i}"' in s,i
    print(n['cell'])
json.dump({"format":"remapster-review-delta/1","summary":"All 15 findings are fixed: the mouths line up at the same width, no way leads to a map that has none there, tunnels are dashed on both sides and the wrecks have one drawing, but for a small step at the stern end on 55/7 and 55/6. Only that is left, as three low findings.","new":N,"changes":[{"id":k,"status":"fixed","why":v} for k,v in C.items()]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 55 (Ilrusi Atoll)

All 15 findings of r0 are fixed. Three new low ones, no medium or worse. I looked at the eight changed maps and at the spots where they meet the others.

## What I am unsure of

- **The step at the wrecks' stern end.** It is about 1.3 yalms high, so by the rule on drops a line there is not wrong. 55/7 now has a line and stairs, 55/6 stairs only, the other wrecks nothing. I ask for the simpler drawing, which most maps have. If the editors want the step shown, it belongs on every wreck.
- **Doors in the mouths (55/1 to 55/2, 55/7 to 55/8).** A boulder fills each gap in the 3D view. The roles and I take it for a door that opens, so the ways stay open.
- **Upper level on 55/6 (about 930,925).** It still has no red arrow at its drops, while other maps have one at such drops. I could not tell whether that is on purpose, so it is no finding.
- **Low shore on 55/8 (about 988,1285).** I do not know whether people can get down there other than by a drop.
""")
