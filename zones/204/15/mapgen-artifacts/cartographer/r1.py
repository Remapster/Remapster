import json
h=json.load(open('out/handoff.json'))
W=" No floor is drawn in it, so that the decorator's water shows."
for e in h:
    if e['id'].startswith('basin'):
        e.pop('meant',None); e['text']=e['text'].replace(", so reach calls each an island","")+W
h.append({"id":"stairs-tone","for":["reviewer"],"text":"Both stairs still have the flat tone of the main floor (F002). compose gives one tone to all floor that no wall parts, and the stairs open into the corridors. The highest height is set to 30, the lowest value mg tone uses here; it changes nothing visible. In trials the stairs got lighter only with a false wall across the foot, or with their floor on floor-L1, which the brief rules out. A visible change needs compose to treat a long climb as an area of its own.","applies_to":{"box":[592,848,960,1136]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Took away floor-2, floor-3 and floor-4. The walls and ledges of the three basins are as they were. My preview has no water in it, so I saw the basins empty, not green.","changed":["floor-2","floor-3","floor-4"]},
{"id":"F002","reply":"question","text":"Not fixed: the stairs still show no change of tone. I set main floor 0 and highest 30 (mg tone raises anything lower to 30), and the colour stayed #f1daa4 from foot to passage. compose gives one tone to all floor that no wall parts, and the stairs open into the corridors. Cutting the stairs into floor pieces of their own changed nothing either. In trials they got lighter, by one faint step (#f3e0b2), only with a wall across the foot, which would shut the way, or on floor-L1, where only the west stairs and none of the measured points of the south stairs changed, and which the brief rules out. I kept neither. Can compose treat a long climb as an area of its own (H-02), or do the editors want the stairs on floor-L1?","changed":[]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("report, round r0\n\nThere were no remarks and no findings.","report, round r1\n\n## This round\n- F001, fixed: the floor in the three basins is gone, so that the water shows. Walls and ledges are unchanged.\n- F002, not fixed: the stairs still have one flat tone. The highest height is now set to 30, the lowest value allowed, with no visible effect. compose tones all floor that no wall parts as one area. It needs a change in compose, or a decision by the editors.\n\nThere are no remarks.")
r=r.replace("- Whether players","- How to give the stairs a tone that climbs (F002).\n- Whether players")
open('out/report.md','w').write(r)
b=open('scratch/build.py').read()
l="for k,a in [('nw','northwest'),('ne','great-hall'),('se','southeast')]: floor(a,'floor-L0',d(basins[k],True))\n"
assert l in b
open('scratch/build.py','w').write("# r0 only: out/drawing.svg was edited by hand since; do not run again\n"+b.replace(l,""))
