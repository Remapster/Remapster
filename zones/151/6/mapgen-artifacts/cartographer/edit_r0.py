import re
p='out/drawing.svg'; s=open(p).read()
def line(i): return re.search(r'<path id="%s"[^>]*/>\n'%re.escape(i),s).group(0)
def rm(i):
    global s; s=s.replace(line(i),'')
def at(i,k,v):
    global s; l=line(i)
    n=re.sub(r' %s="[^"]*"'%k,' %s="%s"'%(k,v),l) if ' %s="'%k in l else l.replace(' d="',' %s="%s" d="'%(k,v))
    s=s.replace(l,n)
def sub(i,*prs):
    global s; l=n=line(i)
    for a,b in prs:
        assert n.count(a)==1,(i,a,n.count(a)); n=n.replace(a,b)
    s=s.replace(l,n)
# style block from today's tokens
tok=open('style/tokens.css').read()
for c in set(re.findall(r'\.(rm-[sf]-\w+)\{',s))|{'rm-s-trail','rm-f-paper'}:
    new=re.search(r'\.%s\{[^}]*\}'%c,tok).group(0)
    if '.%s{'%c in s: s=re.sub(r'\.%s\{[^}]*\}'%c,lambda m:new,s)
    else: s=s.replace('</style>',new+'\n</style>',1)
# garden: grass and earth
at('floor-1','class','rm-f-floor_field'); at('wall-tabb0e','class','rm-s-wall')
# island: stone
at('ledge-t2655f','class','rm-s-wall_built')
# west: covered way
for f in('floor-7','floor-4'): at(f,'class','rm-f-paper')
for f in('floor-4','floor-5','floor-6'): at(f,'data-covered','yes')
for i,d in(('wall-tdd034','M936,922 L966,922 L979,924 L1005,929'),('wall-t44888','M936,934 L966,934 L980,936 L992,943')):
    at(i,'class','rm-s-trail'); at(i,'d',d)
for i in('wall-3','wall-4','wall-9','wall-tf3baf','wall-5'): rm(i)
# bays meet each other on the outer wall, no 2 px slits
ends={'wall-te8c90':('M968,978','M966,980','L968,956','L966,955'),'wall-t0bec8':('M968,1003','M966,1004','L968,981','L966,980'),
'wall-tb51c6':('M968,1028','M966,1031','L968,1006','L966,1004'),'wall-t1f6eb':('M967,943','M966,943'),
'wall-t81a5e':('M995,904','M991,902','L1017,904','L1019,902'),'wall-7':('M1020,904','M1019,902','L1042,904','L1044,902'),
'wall-t84049':('M1045,904','M1044,902','L1067,904','L1069,902'),'wall-td335f':('M1070,904','M1069,902','L1093,904','L1094,902'),
'wall-tac432':('M1144,930','M1146,929','L1144,953','L1146,955'),'wall-8':('M1144,956','M1146,955','L1144,978','L1146,980'),
'wall-tb78a4':('M1144,981','M1146,980','L1144,1003','L1146,1005'),'wall-t8c0a3':('M1144,1006','M1146,1005','L1144,1028','L1146,1029'),
'wall-t8d1a8':('L1096,1080','L1095,1082')}
for i,e in ends.items(): sub(i,*zip(e[::2],e[1::2]))
sub('floor-3',('M966,1031 L966,1029 L','M966,1031 L'),('L966,1006 L966,1003','L966,1004'),('L966,981 L966,978','L966,980'),
('L991,902 L994,902','L991,902'),('L1017,902 L1020,902','L1019,902'),('L1042,902 L1045,902','L1044,902'),('L1067,902 L1070,902','L1069,902'),
('L1146,953 L1146,956','L1146,955'),('L1146,978 L1146,981','L1146,980'),('L1146,1003 L1146,1006','L1146,1005'))
open(p,'w').write(s)
