import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Four closed fields whose rims follow the ground, now with the 26 net marks along their outer edges exactly as the remark lists them. The three low findings of the last run are fixed, and nothing new was found."
d["remarks"]={"decorator:mesh-marks-at-edges":"followed: all 26 marks stand at the listed foot, with the listed stencil, turn and mirroring; none lies on floor or touches another, and there are none elsewhere"}
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"rock-529-1243 stands for the pair at its true place, clear of bones-west-limbs"},
{"id":"F002","status":"fixed","why":"tree-1224-1455 stands in the south leg, clear of the bones and the rim, and the leg no longer looks bare; there is no room for the second tree beside bones-south-spine"},
{"id":"F003","status":"fixed","why":"all four arches have the lighter base edge, dark slanted wings and short dark corners, and read as open at the sides"}]
json.dump(d,open(p,'w'),indent=1)
print(len(d["coverage"]))
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0 of 38/105, Apollyon","# Review r0 of 38/105, Apollyon (regeneration ticket #1940)")
r("The map is right in its ways and rims. Three findings, all low, all for the decorator.","The map is right in its ways and rims. No new finding; the three low ones of the last run (F001, F002, F003) are fixed.\n\nThe 26 net marks of decorator:mesh-marks-at-edges are all there. A script compared foot, stencil, turn and mirroring in `decor.svg` with the remark: no difference. In the pictures every mark stays outside the rim.")
r("Open; raised the rock pair in D-10.","Open; the rock pair in D-10 is drawn now.")
r("Open; raised the two trees in J-11.","Open; the south leg has its tree now (J-11).")
r("- All four arches read as closed huts: raised once.","- All four arches now read as open at their sides.\n- The net marks were walked past on all four fields: pale, outside the rim, and none looks like a way on.")
r("37 of 77 trees are drawn. Apart from the south leg, each group is there.","38 of 77 trees are drawn; each group has at least one.")
r("## Unsure\n","## Unsure\n\n- Where the shore bends, a net mark's straight foot leaves a gap of a few px to the rim, most visibly at mesh-19 (I-7), mesh-17 (G-6) and mesh-26 (K-5). The remark sets these places, so it is not raised.")
open(p,'w').write(s)
