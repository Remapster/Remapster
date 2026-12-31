import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"L-10":"the second name is gone; the valley stays closed at its mouth with bare paper behind",
"L-11":"one name for the maw, its leader ends beside the first line, clear of the pass"})
d['summary']="The map shows the zone as it is in the past, with its closed ways, the rampart and the gated walls, and every exit's name and map number stands clear. The Cavernous Maw now has one name and one leader. Nothing is open."
d['changes']=[{"id":"F003","status":"fixed","why":"map.svg has one label and one leader for the maw, under the id teleport.maw_past_left:120; its place and leader are the approved original's, going round the red arrow. svgq leaders flags the leader only because it knows it by the old id"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
for a,b in [("# Review r0 of 98/0","# Review r1 of 98/0"),
("One medium finding for the decorator: the Cavernous Maw has its name and leader twice. F001 and F002 are fixed, both new remarks are followed, and the map numbers of ticket #92 stand clear.",
"No finding is open. F003 is fixed: the Cavernous Maw has one name and one leader. F001 and F002 were fixed in r0, both new remarks are followed, and the map numbers of ticket #92 stand clear."),
("The way is clear, but two leaders cross it: raised.","The way is clear. One leader crosses it, as on the original; the second one is gone (F003).")]:
    assert a in s,a
    s=s.replace(a,b)
open(p,'w').write(s)
