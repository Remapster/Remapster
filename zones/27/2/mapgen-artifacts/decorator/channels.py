import re,json
b=open('brief.md').read()
g=lambda a,z:re.search(a+r' (M[^a-z]*?Z)'+z,b).group(1)
W={'sewer-north':g('in px: north',' ;'),'sewer-east':g('; east',' ;'),'sewer-middle':g('; middle',' ')}
p='out/decor.svg'; s=open(p).read()
for k,d in W.items():
    assert 'water-'+k not in s
    head=re.search(r'<g id="%s"[^>]*>\n'%k,s).group(0)
    s=s.replace(head,head+f'<path id="water-{k}" data-layer="water" class="rm-f-pond" d="{d}"/>\n')
def mv(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m.group(1)+d,s); assert n==1
for n,y in enumerate((1085,1089,1093),1): mv(f'stairs-channel-middle-{n}',f'M1146,{y} L1158,{y}')
for n,y in enumerate((443,447,451),1): mv(f'stairs-channel-north-{n}',f'M1402,{y} L1414,{y}')
for n,y in enumerate((644,648,652),1): mv(f'stairs-channel-room-{n}',f'M1683,{y} L1695,{y}')
for n,x in enumerate((1341,1345,1349),1): mv(f'stairs-channel-east-1-{n}',f'M{x},762 L{x},774')
for n,x in enumerate((1607,1611,1615),1): mv(f'stairs-channel-east-2-{n}',f'M{x},1018 L{x},1030')
for n,o in enumerate((1,4,7),1): mv(f'stairs-channel-south-{n}',f'M{874-o},{1156+o} L{892-o},{1174+o}')
open(p,'w').write(s)
