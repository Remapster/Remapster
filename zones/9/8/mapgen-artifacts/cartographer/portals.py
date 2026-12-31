import re,json
p='out/drawing.svg'; s=open(p).read()
for g in ('north-rooms','north-loop','east-rooms','east-loop','west-rooms','west-loop'):
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1,g
def d(i,v):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+v,s); assert n==1,i
nw="L969,1043 C962,1022 968,998 984,982 L980,973 L979,966 L979,928"
ne="L1005,969 C1026,962 1050,968 1066,984 L1075,980 L1082,979 L1120,979"
se="L1079,1005 C1086,1026 1080,1050 1064,1066 L1068,1075 L1069,1082 L1069,1158"
sw="L1043,1079 C1022,1086 998,1080 982,1064 L973,1068 L966,1069 L928,1069"
south="L1082,1158 L1082,1210 L1030,1210 L1030,1197 L1018,1197 L1018,1210 L966,1210 L966,1133 L909,1133 L909,1360 L883,1360 L883,1107 L966,1107 L966,1094 L1018,1094 L1018,1171 L1030,1171 L1030,1158 L1043,1158"
old=re.search(r'id="floor-1".* d="([^"]*)',s)[1]; assert south in old
d('wall-t1dcb0','M928,1043 '+nw); d('wall-t7c014','M1005,928 '+ne)
d('wall-t7a40b','M1120,1005 '+se); d('wall-t86f18','M1043,1158 '+sw)
d('floor-1',f'M928,1043 {nw} L1005,928 {ne} L1120,1005 {se} {south} {sw} Z')
fl=''.join(f'<path id="{i}" class="rm-f-floor_built" data-layer="context" data-covered="no" d="{v}"/>\n' for i,v in (
 ('floor-3','M979,928 L979,880 L1005,880 L1005,928 Z'),
 ('floor-4','M1120,979 L1168,979 L1168,1005 L1120,1005 Z'),
 ('floor-5','M928,1043 L880,1043 L880,1069 L928,1069 Z')))
s=s.replace('</g>\n<g id="south-rooms"',fl+'</g>\n<g id="south-rooms"')
open(p,'w').write(s)

p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('loops-from-game-map','long-rooms','hall-zone-lines','narrow-doorways')]
A=["surveyor","decorator","reviewer"]; B=A[1:]
new=[
 dict(id='behind-portals-left-off',**{'for':A},text="By remark corridors-fade-behind-portals, the rooms and corridor loops behind the three coloured portals are left off, though the game map draws them. Players reach only the round hall, the south rooms and the way to Beaucedine Glacier. The empty land there is no gap, and nothing of these rooms or loops (floor, walls, labels, markers) belongs on the map.",applies_to={'box':[826,826,1222,1222]}),
 dict(id='portal-corridors',**{'for':B},text="The corridors' floor and both side walls end at the portals, open, with no wall line across: north (red) at y 928, x 979 to 1005; east (green) at x 1120, y 979 to 1005; west (blue) at x 928, y 1043 to 1069. The coloured waves across these openings are the decorator's. Behind each lies a piece of 48 px in context (floor-3, floor-4, floor-5) with data-covered=\"no\", which compose fades out.",applies_to={'box':[880,880,1168,1069]}),
 dict(id='narrow-doorways',**{'for':B},text="By remark narrow-doorways, the doorway between the two south rooms at (1030,1184) is drawn at its measured width of 10 px, though the game map shows it at full width. It is open, not a gap to close. The other narrow doorways of earlier rounds lay behind the portals and are gone with the rooms. Pillars along the halls are left out.",applies_to={'box':[1018,1171,1043,1197]})]
h=new+h
for e in h:
    if e['id']=='no-holes':
        e['text']="This map has no holes and no pits: the floor is closed everywhere in the data."; e['applies_to']={'box':[880,880,1168,1395]}
json.dump(h,open(p,'w'),indent=1)
