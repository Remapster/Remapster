import re
p='out/decor.svg';s=open(p).read()
lines=s.split('\n');out=[];n=0
pts=["1350,791 1357,810 1358,835 1377,881","1418,945 1436,979","1480,1072 1472,1090 1471,1107","1434,1178 1421,1202","1388,1289 1365,1317 1344,1354"]
for l in lines:
    m=re.match(r'<path id="shell-(\d)"',l)
    if m:
        i=int(m[1]);l=f'<polyline id="crystal-chain-{i}" data-layer="decorations" class="rm-s-detail" data-chain="crystal-chain" points="{pts[i-1]}"/>';n+=1
    if 'id="hill-27"' in l: l=l.replace('x="1312" y="1008"','x="1320" y="1014"');n+=1
    if 'id="hill-47"' in l: l=l.replace('y="1191.4"','y="1197.4"');n+=1
    out.append(l)
assert n==7
open(p,'w').write('\n'.join(out))
