p='out/decor.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('<path id="culinarians-link" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M588,1083 L603,1078 L608,1091 L593,1096 Z" data-unreached="1"/>',
'<path id="culinarians-link" data-layer="landmarks" class="rm-f-paper" d="M585,1084 L603,1078 L608,1091 L590,1097 Z" data-unreached="1"/>\n<path id="culinarians-link-sides" data-layer="landmarks" class="rm-s-building" d="M589,1082.7 L599.5,1079.2 M593.5,1095.8 L604,1092.3" data-unreached="1"/>')
rep(' C1373,1577 1365,1587 1357,1587 L1325,1587 C1319,1587 1316,1577 1312,1568 L1299,1541',' L1312,1568 L1299,1541')
i=s.index('<path id="bank.blacktea-end"'); j=s.index('\n',i); s=s[:i]+s[j+1:]
open(p,'w').write(s)
