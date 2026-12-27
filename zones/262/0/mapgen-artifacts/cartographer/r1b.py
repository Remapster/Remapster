import json
R=[{"id":"F001","reply":"fixed","text":"wall-91 now ends at the coast corner (1352,1425), where coast.south-east begins. Only its last five points are gone; the west and south side is unchanged. The open-coasts handoff says so too.","changed":["wall-91"]},
{"id":"F002","reply":"fixed","text":"The shaft is a pit now: wall-101, one closed outline with data-pit, from (822,1479) to (834,1491), with a bow as its north edge. Its other sides run along wall-17, which reaches 2 px farther south for it. floor-2 ends at the bow.","changed":["wall-101","wall-17","floor-2"]},
{"id":"F003","reply":"fixed","text":"wall-26 bends north into an inlet between x 674 and 732, up to y 1449, so the two tips show. A land bridge about 20 px wide stays between the inlet and the closed end of the river.","changed":["wall-26"]}]
json.dump(R,open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
def r(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
r("round r0\n\nFirst round: no remarks and no findings to answer.","round r1\n\n## Changed in r1\n- F001: wall-91 ends at the coast corner (1352,1425); the piece that ran north into the land is gone.\n- F002: the shaft at the south end of the sand clearing is a pit (wall-101), cut out of floor-2.\n- F003: the free coast wall-26 has an inlet at about (703,1450), so the two tips of the game map show.")
r("- The funnel at the south end of the sand clearing (828,1486): no floor is known below, and it has no mark.\n","- The free coast in the south-west: the inlet follows the game map, but the data has nothing there to check it against.\n")
open('out/report.md','w').write(t)
