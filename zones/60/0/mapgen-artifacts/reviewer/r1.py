import json
c={"H-5":"bowsprit runs on over the bow wall, platform and foredeck now close in tone",
"G-6":"foredeck lighter than before, rim unchanged",
"H-6":"bowsprit reaches its foot at y 763 inside the platform's ledge; platform hardly lighter than the foredeck",
"I-6":"foredeck lighter, rim and hull unchanged",
"G-7":"foredeck wing has the foredeck's tone, closed at y 951",
"H-7":"foredeck lighter, the tone changes along both flights, no seam",
"I-7":"foredeck wing has the foredeck's tone, closed at y 951",
"G-8":"unchanged, bulwark right","H-8":"foot of the stairs has the main deck's tone, no seam",
"I-8":"unchanged, bulwark right","G-9":"unchanged, west fence closed","H-9":"unchanged, hold entrance open",
"I-9":"unchanged, gate _1o2 open, bulwark closed at _1o3 as 3D shows it",
"G-10":"unchanged, west side deck pale","H-10":"hold keeps the main deck's tone; ledges, shadows and flights show that it is lower",
"I-10":"unchanged, east side deck and bay of the hold right","G-11":"unchanged","H-11":"unchanged, landing, door _1o1 and steps right","I-11":"unchanged"}
d={"format":"remapster-review-delta/1",
"summary":"The foredeck is now lighter than the main deck, with the change on the stairs, and the bow platform no longer stands out. The bowsprit has its full length. The hold keeps the main deck's tone, which the scale's minimum width does not let anybody change without losing the foredeck's.",
"remarks":{},"coverage":c,"new":[],
"changes":[
{"id":"F001","status":"accepted","why":"The foredeck is lighter, the change lies on the stairs, and the bow platform is hardly lighter than the foredeck. The hold stays plain. The reason holds: with a scale of at least 120 yalm, one step below and one above add up to 30 yalm, and hold and foredeck are 16.5 apart, so only one of them can have a tone. Ledges, their shadows and four flights show the hold as lower. The handoff tone puts the other choice to the editors."},
{"id":"F002","status":"fixed","why":"The bowsprit runs to y 763, its foot in the 3D view, and ends inside the platform's ledge, which is unchanged."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0 of 60/0","# Review r1 of 60/0")
r("Two findings: the floor tones (cartographer, medium) and the length of the bowsprit (decorator, low).","Nothing is open. F001 (floor tones) is accepted: the foredeck is lighter now, the hold keeps the main deck's tone. F002 (bowsprit) is fixed. No new findings.")
r("Nothing but the stairs shows the climb of 8 yalms: raised.","The foredeck is lighter than the main deck, so the climb shows (F001). Walked again in r1.")
r("## Unsure\n","## Unsure\n\n- For the editors: only one of foredeck and hold can have a tone of its own while mg keeps the scale at least 120 yalm wide. The cartographer chose the foredeck; the handoff `tone` has the values for a dark hold instead.")
open(p,'w').write(s)
