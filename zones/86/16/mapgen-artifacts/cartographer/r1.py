import json
L=lambda s:' L'.join(s.split())
s=open('out/drawing.svg').read()
def rep(a,b,n):
    global s
    a,b=L(a),L(b); assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("912,1033 926,1049 935,1052 948,1061","912,1033 924,1046 925,1049 922,1052 918,1052 915,1050 910,1055 918,1060 925,1060 931,1056 932,1053 935,1052 948,1061",2)
cave="1066,1050 1064,1053 1062,1052 1060,1050 1060,1046 1062,1043 1057,1038 1052,1046 1052,1053 1056,1059 1060,1060"
rep("1066,1050 1060,1056 1056,1067",cave+" 1060,1063 1056,1067",1)
rep("1066,1050 1060,1056",cave,1)
rep("1060,1056 1056,1067","1060,1060 1060,1063 1056,1067",1)
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='holes-left-out':
        e['text']="Of the six dark holes in the rock at the three dips, two are drawn as short side caves, closed at their end: west of the dip at (936, 1043) and north-west of the dip at (1069, 1064). People can walk in there; the game map does not show them. The other four start 3 to 5 yalm up the rock and are left out on purpose, as are the burrows high in the hall's walls and the four small ledges about 4 yalm up."
    if e['id']=='dips-plain-floor': e['text']+=" The same goes for the two side caves there: floor, no water."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Both side caves are drawn as floor of level 0, open at the mouth and closed at the end, with the edge taken from the height map. The floor goes from -11.6 in the dip to -12.4 in the cave with no step over 1 yalm, and the 3D shows a mouth people fit through, so I agree. The other four holes stay out. The handoff says so now.","changed":["floor-1","wall-t87797","wall-t56eee","wall-t50a96"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Everbloom Hollow, 86/16, round r0\n\nThere were no remarks and no findings.\n","# Everbloom Hollow, 86/16, round r1\n\nThere were no remarks from the editors.\n\n## Changed in r1\n- F001, fixed: the two side caves at the dips near (936, 1043) and (1069, 1064) are drawn as floor, open at the mouth and closed at the end. Nothing else was changed.\n")
r=r.replace("- The side holes at the dips, the burrows,","- Four of the six side holes at the dips, which start 3 to 5 yalm up the rock, the burrows,")
r=r.replace("- Whether people can get into the side holes at the dips. The data has some floor in them.\n","")
r=r.replace("- It closes the three passages","- It does not show the two side caves (F001).\n- It closes the three passages")
open('out/report.md','w').write(r)
