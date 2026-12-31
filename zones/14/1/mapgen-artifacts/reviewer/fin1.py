import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"J-8":"unchanged, corridor walls even and closed","K-9":"bare paper, nothing drawn; the zone marker of F002 lies here, off the corridor"})
d["summary"]="The map is right and can be read: hall, stairs, landing and corridor are open where people walk, and each exit has one name. The double name at the west platform is gone. Only the two hand-set markers of the data are still beside their things."
d["changes"]=[
{"id":"F001","status":"fixed","why":"The finished map has one La Theine Plateau, beside the steps of the west platform, clear of all lines. The name outside the hall and its leader through the wall are gone."},
{"id":"F002","status":"open","why":"The data has not changed: the markers are still at 1334,1087 and 965,1087. This is for the editors."}]
d["new"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("# Review r0 of","# Review r1 of")
sub("One medium finding for the decorator (La Theine Plateau is named twice) and one low finding for the data (two hand-set markers).","F001, the double name La Theine Plateau, is fixed. F002, two hand-set markers of the data, stays open for the editors. Nothing new. This review walked only the first route again; the others are as in r0.")
sub("Raised: the second name and its leader, which looks like a way through the west wall.","Walked again in r1: one name beside the steps, no leader, and the west wall reads as closed (F001).")
sub("- Whether compose lets a label with the same id replace its own. The checks do; compose itself is not in this folder.\n","")
open('out/report.md','w').write(r)
