p='out/decor.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
import re
rep('L1102,988 L1078,988 L1078,979 L1075,972 L1068,969 L1043,969 L1037,973 L1033,984 L1033,999 L1036,1010 L1045,1014 L1068,1014 L1075,1011 L1078,1005 L1078,996 L1098,996 L1097,1006','L1102,988 L1101,995 L1098,1000 L1097,1006')
rep('L1053,940 L1053,928 Z"/>','L1053,940 L1053,928 Z M1075,980 L1068,973 L1044,973 L1037,980 L1037,1004 L1044,1011 L1068,1011 L1075,1004 Z"/>')
rep('id="water.pool" data-layer="water" class="rm-f-pond"','id="water.pool" data-layer="water" class="rm-f-pond" fill-rule="evenodd"')
s,n=re.subn(r'<path id="island-tower".*?/>\n','',s); assert n==1
s,n=re.subn(r'<circle id="brazier-\d".*?/>\n','',s); assert n==2
rep('data-name="East Room">\n','data-name="East Room">\n<circle id="fire-stand" data-layer="decorations" class="rm-f-tree" cx="1248" cy="992" r="2.5"/>\n')
L=[]
for y in range(1092,1113,5): L.append((1050,y,1062,y))
for x in range(1047,1001,-5): L.append((x,1115,x,1126))
for y in range(1112,1091,-5): L.append((986,y,998,y))
g='<g id="south-stairway" data-name="South Stairway">\n'+''.join(f'<path id="stair-south-{i}" data-layer="stairs" class="rm-s-stair" d="M{a},{b} L{c},{d}"/>\n' for i,(a,b,c,d) in enumerate(L,1))+'</g>\n'
rep('<g id="east-room"',g+'<g id="east-room"')
open(p,'w').write(s)
