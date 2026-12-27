import re,json
p='out/decor.svg'; s=open(p).read()
css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+css+'\n'+m[2],s,flags=re.S)
s,n=re.subn(r'<path id="pit\.[^>]*/>\n','',s); print('pits out',n)
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('L1183,1307 L1177,1316 L1193,1322 L1213,1320','L1183,1307 L1190,1313 L1202,1321 L1213,1320')
rep('class="rm-f-rock rm-s-building" d="M1250,1040 L1256,1039 L1260,1043 L1259,1049 L1254,1051 L1249,1048 Z"','class="rm-f-paper rm-s-building" d="M1251,1044 L1256,1042 L1260,1045 L1259,1050 L1254,1052 L1249,1049 Z"')
rep('L1034,1086 Z"/>','L1035,1085 Z"/>')
rep('<path id="abbey.nave"','<path id="abbey.bridge.stairs" data-layer="stairs" class="rm-s-stair" d="M1081,1027 L1078,1031 M1084,1029 L1081,1034 M1087,1031 L1084,1036"/>\n<path id="abbey.nave"')
open(p,'w').write(s)
