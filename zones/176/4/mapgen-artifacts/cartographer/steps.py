p='out/drawing.svg'; s=open(p).read()
# the walls (and the floor's edge with them) get a point where each ledge ends
for a,b in [("L1177,838 L1146,847","L1177,838 L1168,841 L1149,847 L1146,847"),
            ("L1204,877 L1194,865 L1186,844","L1203,878 L1194,865 L1190,857 L1186,844"),
            ("L1146,881 L1157,877 L1168,881 L1179,900 L1190,903 L1205,912","L1146,881 L1152,878 L1157,877 L1167,880 L1168,881 L1174,890 L1179,900 L1190,903 L1202,909 L1205,912")]:
    n=s.count(a); assert n==2,(a,n); s=s.replace(a,b)
L=["M1149,847 L1142,854 L1140,862 L1144,871 L1152,878","M1168,841 L1161,850 L1159,861 L1161,872 L1167,880",
   "M1190,857 L1181,863 L1176,873 L1174,890","M1203,878 L1198,893 L1202,909"]
new=''.join(f'<path id="ledge-{123+i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n' for i,d in enumerate(L))
assert 'ledge-123' not in s
k='</g>\n<g id="crossings"'; assert s.count(k)==1
open(p,'w').write(s.replace(k,new+k))
