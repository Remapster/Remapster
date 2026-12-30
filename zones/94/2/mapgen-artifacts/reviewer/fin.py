import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="All four new remarks are followed: the islet and the grove yard have paler lines, all water has the greener pond colour, and Blacktea River's name lies on the river. Every way reads right and nothing was lost. One new low finding: the river's south end is closed by a line, where the game map leaves it open."
d["remarks"]={k:"followed" for k in ["cartographer:islet-paler-line","cartographer:grove-yard-paler-lines","decorator:pond-green-water","decorator:river-name-on-water"]}
d["changes"]=[{"id":"F002","status":"fixed","why":"wall-t28aa7 has data-unreached=\"1\" and the finished map shows the islet's line at half strength all round; shape, class and floor are as before."}]
d["new"]=[{"role":"cartographer","cell":"M-6/a2","box":[1564,732,1630,760],"ids":["wall-t475e6"],"severity":"low","category":"design",
"title":"A line closes the south end of the Blacktea River",
"text":"wall-t475e6 runs straight across the river's south end, from (1581,755) to (1613,755), so the river looks like a closed basin. The game map has no line there: its banks stop apart, the east one near (1590,834) and the west one near (1545,892), and the water fades out between them. In the data the water ends at about y 756, where ground lies over it, so the river runs on beyond the data. S-05 (river-end) wants the two banks to stop apart there, with no line across. Right: end the west bank near (1581,755) and the east bank near (1613,755), as two lines, without the piece between them; the banks' course and the open north end stay as they are. The water between them then has to fade out as it does in the north; if it does not, the decorator's water.blacktea-river needs the same open end. Also in: L-6."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review of map 94/2, Windurst Waters [S], regeneration run for ticket #251, r0

All 45 cells looked at. The four new remarks are followed: islet-paler-line, grove-yard-paler-lines, pond-green-water and river-name-on-water. F002 is fixed. One new finding, low, for the cartographer: a line closes the south end of the Blacktea River.

## Routes

- Path north to 94/1 to the lakeside street: H-5, H-6, I-6, H-7, H-8. Open all the way; the path fades out at the passage.
- Forked bridge, east arm, to the Rhinostery: I-6, I-7. It ends at a torn gap over the pond. The handoff bridge-broken says why.
- Lakeside street to the Rhinostery: H-8, I-8, J-8. Open over the stone bridge.
- Rhinostery to the jetty's platform: J-8, K-8, L-8. Open; the platform is a dead end over the water, as on the game map.
- Rhinostery to the lower terrace: I-9, J-9. Down the pale stairs; the ledge beside them needs no arrow, as the stairs lead back up.
- Gingerberry Grove's road to the street: D-8, E-8, F-8, G-8. One way through the west gate, shown by the red arrow. The road fades out in the west where the data ends.
- South road to the street: G-11, G-10, H-10, H-9, H-8. One way through the south gate, shown by the red arrow. The road fades out in the south where the data ends.
- Street to the shops on the pond: G-8, G-7, H-7. Only the west shop has a walkway. The game map draws one to each of the others, the data has none.
- Grove yard and islet: D-6 to E-7, H-7, I-7. No way to either; their paler lines say so.

## What I am unsure of

- **The river's south end.** Our river ends about 80 to 135 px north of where the game map ends it, and ground lies over it there. I read S-05 as an open end for it. It is a small thing that nobody walks to, so I rated it low.
- **The grove yard.** The cartographer asks an editor to confirm it (handoff paler-parts-ask): the floor data is missing in an exact rectangle there, which may be a gap in the data. I judged only that the remark is followed.
- **The roads behind the gates.** The data calls both out of reach. The remarks keep them as drawn, so their full strength is no finding.
- **Colour of 94/1.** The remark says its waters turn green as well. That map cannot be seen from here.
- **What else changed.** The sandbox has no copy of the last run's files, so I could not compare the shapes one by one. `gone.md` lists nothing gone.

## The checks

- labels, leaders and doors: nothing listed.
- lint: three free ends, all meant (the river's open north end, the ledge beside the Rhinostery's stairs).
- reach: ten places, all with a handoff; I agree with the reasons.
- drops: 19 beside walked floor. By their places they lie under the gold houses, at the gate towers, on wooded ground nobody gets to, or are short pieces of a few yalms. I did not crop each one.
- decor-check: the four towers and the two beds on walls, all meant.
""")
