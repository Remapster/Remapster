import re
p='out/drawing.svg'; s=open(p).read()
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def line(i): 
    return re.search(r'<(?:path)[^>]*id="%s"[^>]*/>\n'%i,s).group(0)
SH="M1048,979 L1064,979 L1069,984 L1069,1000 L1064,1005 L1048,1005 L1043,1000 L1043,984 Z"
ISL="M1078,988 L1078,979 L1075,972 L1068,969 L1043,969 L1037,973 L1033,984 L1033,999 L1036,1010 L1045,1014 L1068,1014 L1075,1011 L1078,1005 L1078,996"
# garden floor: the bridge to the island is gone, the shore closes; the island stands alone
one("L1098,996 "+ISL.replace("M1078,988 L1078,979","@").replace("@","")[0:0]+"L1078,996 L1078,1005 L1075,1011 L1068,1014 L1045,1014 L1036,1010 L1033,999 L1033,984 L1037,973 L1043,969 L1068,969 L1075,972 L1078,979 L1078,988 L1102,988","L1098,996 L1102,988")
one("M1053,985 L1059,985 L1063,989 L1063,995 L1059,999 L1053,999 L1049,995 L1049,989 Z\"/>\n<path id=\"floor-3\"", ISL+" Z "+SH+"\"/>\n<path id=\"floor-3\"")
for i in("wall-t34ce4","wall-t6ae6a"): s=s.replace(line(i),"")
one(line("wall-t2655f"),'<path id="wall-t2655f" data-layer="walls-hidden" class="rm-s-wall_built" d="%s Z"/>\n'%ISL)
w1=line("wall-1"); one(w1,w1.replace("L1102,988\"","L1102,988 L1098,996\""))
# shaft moves to the gallery
s=s.replace(line("wall-td199f"),"")
# platform and bridge
PL="M991,988 L1030,988 L1033,979 L1041,970 L1052,966 L1052,953 L1060,953 L1060,966 L1071,970 L1079,979 L1082,988 L1095,988 L1095,996 L1082,996 L1079,1005 L1071,1014 L1060,1018 L1060,1031 L1052,1031 L1052,1018 L1041,1014 L1033,1005 L1030,996 L991,996"
f2=line("floor-2"); a="L986,979 L990,985 L992,992 L990,999 L986,1005"
assert f2.count(a)==1
rev=" ".join(["L"+x for x in PL[1:].split(" L")])
n=f2.replace(a,"L986,979 L990,985 "+rev+" L990,999 L986,1005")
assert n.rstrip().endswith('Z"/>')
one(f2,n.replace('Z"/>','Z '+SH+'"/>'))
g=line("wall-t41938"); a="L986,1005 L990,999 L992,992 L990,985 L986,979"
assert a in g
one(g,g.replace(a,"L986,1005 L990,999 L991,996 M991,988 L990,985 L986,979")
 +'<path id="wall-t6f001" data-layer="walls" class="rm-s-wall_built" d="%s"/>\n'%PL
 +'<path id="wall-t6e66a" data-layer="walls" class="rm-s-wall_built" d="%s"/>\n'%SH)
# covered stairway
one(line("floor-3"),"")
one('<g id="east-room"','''<g id="south-stairway" data-name="South Stairway">
<path id="floor-7" data-layer="floor-L0" class="rm-f-paper" d="M1049,1082 L1063,1082 L1063,1127 L985,1127 L985,1088 L999,1088 L999,1114 L1049,1114 Z"/>
<path id="floor-8" data-layer="context" class="rm-f-paper" data-covered="yes" d="M985,1088 L999,1088 L999,1056 L985,1056 Z"/>
<path id="wall-7" data-layer="walls" class="rm-s-trail" d="M1063,1082 L1063,1127 L985,1127 L985,1088"/>
<path id="wall-8" data-layer="walls" class="rm-s-trail" d="M1049,1082 L1049,1114 L999,1114 L999,1088"/>
</g>
<g id="east-room"''')
open(p,'w').write(s)
