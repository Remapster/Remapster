import re
p='out/drawing.svg'; s=open(p).read()
R='A57.5,57.5 0 0 1 '
W='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'
F='<path id="%s" class="rm-f-floor_built" data-layer="floor-L1" d="%s"/>'
nw='L1008,978 Q1007,989 998,990 Q990,990 990,998 Q989,1007 978,1008 L969,1007'
sw='L978,1040 Q989,1041 990,1050 Q990,1058 998,1058 Q1007,1059 1008,1070 L1007,1079'
se='L1040,1070 Q1041,1059 1050,1058 Q1058,1058 1058,1050 Q1059,1041 1070,1040 L1079,1041'
def rev(q,start):  # the same curve walked backwards; q starts after `start`
    t=re.findall(r'[LQ][^LQ]*',q); cur=start; segs=[]
    for c in t:
        a=c[1:].split(); segs.append((c[0],cur,a)); cur=a[-1]
    return ' '.join('L'+f if k=='L' else 'Q%s %s'%(a[0],f) for k,f,a in reversed(segs))
pit=('M1016,967 L1016,1005 A20.6,20.6 0 1 0 1032,1005 L1032,981 Q1039,982 1044,988 Q1052,993 1060,989 L1065,984 '
 +R+'1079,1041 '+rev(se,'1041,1079')+' '+R+'1007,1079 '+rev(sw,'969,1041')+' '+R+'969,1007 '+rev(nw,'1007,969')+' '+R+'1016,967 Z')
L=['<g id="round-hall" data-name="Round Hall">',
F%('floor-8','M1007,969 '+nw+' L966,1005 L954,1005 L954,979 L966,979 L977,982 L982,984 L984,982 L982,977 L979,966 L979,954 L1005,954 L1005,966 Z'),
F%('floor-9','M969,1041 '+sw+' L1005,1082 L1005,1094 L979,1094 L979,1082 L982,1071 L984,1066 L982,1064 L977,1066 L966,1069 L954,1069 L954,1043 L966,1043 Z'),
F%('floor-10','M1041,1079 '+se+' L1082,1043 L1094,1043 L1094,1069 L1082,1069 L1071,1066 L1066,1064 L1064,1066 L1066,1071 L1069,1082 L1069,1094 L1043,1094 L1043,1082 Z'),
F%('floor-11','M1016,967 '+R+'1041,969 L1043,966 L1043,954 L1069,954 L1069,966 L1067,977 L1065,984 L1060,989 Q1052,993 1044,988 Q1039,982 1032,981 L1032,1005 A20.6,20.6 0 1 1 1016,1005 Z'),
W%('wall-tf40b9','M979,954 L979,966 L982,977 L984,982 L982,984 L977,982 L966,979 L954,979'),
W%('wall-tf060a','M954,1069 L966,1069 L977,1066 L982,1064 L984,1066 L982,1071 L979,1082 L979,1094'),
W%('wall-tf4a2a','M1069,1094 L1069,1082 L1066,1071 L1064,1066 L1066,1064 L1071,1066 L1082,1069 L1094,1069'),
W%('wall-t675ca','M1069,954 L1069,966 L1067,977 L1065,984'),
W%('wall-tedc67','M1005,954 L1005,966 L1007,969'),
W%('wall-t878d5','M1016,967 '+R+'1041,969 L1043,966 L1043,954'),
W%('wall-t211fb','M954,1005 L966,1005 L969,1007'),
W%('wall-tc7aed','M954,1043 L966,1043 L969,1041'),
W%('wall-t05f46','M1005,1094 L1005,1082 L1007,1079'),
W%('wall-8','M1043,1094 L1043,1082 L1041,1079'),
W%('wall-t28d4d','M1094,1043 L1082,1043 L1079,1041'),
(W%('ledge-t75f54',pit)).replace(' d="',' data-pit="1" d="'),'</g>']
i=s.index('<g id="round-hall"'); j=s.index('</g>',i)+4
s=s[:i]+'\n'.join(L)+s[j:]
s=s.replace('data-layer="context" d=','data-layer="context" data-covered="no" d=')
st=re.search(r'<style[^>]*>.*?</style>',s,re.S)[0]
tok=open('style/tokens.css').read()
for c in re.findall(r'\.(rm-[\w-]+)\{',st):
    m=re.search(r'\.'+c+r'\s*\{[^}]*\}',tok)
    if m: s=re.sub(r'\.'+c+r'\{[^}]*\}',lambda _:re.sub(r'\s*\n\s*','',m[0]),s,count=1)
open(p,'w').write(s)
