import re
p='out/decor.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('d="M1018,793 L1018,780','d="M1031,793 L1018,793 L1018,780')
rep('d="M1018,871 L1018,884','d="M1031,871 L1018,871 L1018,884')
rep('d="M1094,793 L1094,781','d="M1081,793 L1094,793 L1094,781')
rep('L1094,883 L1094,871"','L1094,883 L1094,871 L1081,871"')
deck='<path id="trestle-west-deck" data-layer="landmarks" class="rm-s-building" d="M373,1046 L399,1073"/>\n'
b='<path id="trestle-west-block-%s" data-layer="landmarks" class="rm-f-paper rm-s-building" d="%s"/>\n'
rep(deck,deck+b%('north','M363,1048 L373,1058 L338,1093 L328,1083 Z')+b%('south','M387,1073 L397,1083 L363,1117 L353,1107 Z'))
s,n=re.subn(r'<path id="firewater-basin"[^>]*/>','<circle id="firewater-basin" data-layer="landmarks" class="rm-f-vegetation rm-s-building" cx="826" cy="1062" r="56"/>',s); assert n==1
open(p,'w').write(s)
