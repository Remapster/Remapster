p='out/drawing.svg'
s=open(p,encoding='utf-8',newline='').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
new="L1047,954 L1054,952 L1067,950 L1069,946 L1071,942 L1077,940 L1080,938 L1081,925 L1086,921"
r("L1045,959 L1052,960 L1068,958 L1082,960 L1087,955 L1088,940 L1086,925 L1088,908","L1045,959 "+new+" L1088,908")
r("M1045,959 L1052,960 L1068,958 L1082,960 L1087,955 L1088,940 L1086,925 L1088,908","M1086,921 L1088,908")
r('d="M1045,959 L1047,954 L1054,952 L1067,950"','d="M1045,959 '+new+'"')
r('<path id="ledge-t280e8" class="rm-s-wall" data-layer="walls" d="M1080,938 L1081,925 L1086,921"/>\n','')
open(p,'w',encoding='utf-8',newline='').write(s)
