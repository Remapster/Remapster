import re
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'(<path id="water\.spring-\w+" data-layer="water" class=")rm-f-water"',r'\1rm-f-pond"',s); assert n==3
s,n=re.subn(r'<path id="giant-clam-ribs".*?/>\n','',s); assert n==1
s,n=re.subn(r'<path id="giant-clam".*?/>','<use id="giant-clam" data-layer="decorations" href="#rm-giant-clam" x="714" y="1290.9" width="16" height="13.2"/>',s); assert n==1
L=["M1206,1025 L1212,1034 L1216,1046 L1217,1061",
"M1210,1013 L1219,1023 L1225,1034 L1228,1046 L1227,1058",
"M1217,1011 L1227,1024 L1232,1036 L1234,1047 L1234,1056",
"M1223,1009 L1230,1016 L1237,1026 L1240,1037 L1240,1048",
"M1241,1017 L1244,1026 L1246,1035 L1247,1042",
"M1248,1014 L1250,1022 L1251,1030 L1251,1039",
"M1256,1015 L1259,1022 L1260,1030 L1260,1039"]
t=''.join(f'<path id="hall-step-{i+1}" data-layer="stairs" class="rm-s-stair" d="{d}"/>\n' for i,d in enumerate(L))
g='<g id="tunnel-floor" data-name="Tunnel floor">\n'; assert g in s
s=s.replace(g,g+t)
if '.rm-s-stair{' not in s:
  a=next(l for l in open('style/tokens.css') if l.startswith('.rm-s-stair{'))
  s=s.replace('.rm-s-building{',a+'.rm-s-building{',1)
open(p,'w').write(s)
