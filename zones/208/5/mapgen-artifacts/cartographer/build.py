import re
A=[('west-tunnel','t2632f','n','487,994 510,992 520,994 552,1006 580,1006 609,1008 618,1005 624,999 626,980 622,966 621,951 618,935 618,922 620,908 628,897 636,887 645,881 657,877 675,875 707,878 723,883'),
('west-chamber','t4dd9a','b','723,883 723,864 787,864 787,889'),
('west-corridor','t1aa31','b','787,889 800,889 800,883 973,883 1005,851 1011,851 1011,857 1024,857'),
('northwest-hall','t1c39b','b','1024,857 1024,768 1152,768 1152,793'),
('northwest-corridor','t9801c','b','1152,793 1165,793 1165,787 1171,787 1203,755 1242,755 1242,761 1254,761'),
('north-corridor','t2156e','b','1254,761 1254,742 1267,742 1267,653 1136,653')]
B=[('north-corridor','t44534','b','1136,627 1293,627 1293,742'),
('cross-hall','t74bde','b','1293,742 1306,742 1306,998 1529,998'),
('northeast-corridor','t5ec9a','b','1529,998 1529,986 1523,986 1523,947 1491,915 1491,909 1497,909 1497,896'),
('northeast-hall','t4d3a3','b','1497,896 1408,896 1408,768 1536,768 1536,896 1511,896'),
('northeast-corridor','t4bbe0','b','1511,896 1511,909 1517,909 1517,915 1549,947 1549,986 1543,986 1543,998'),
('cross-hall','tf4c5f','b','1543,998 1562,998 1562,1050 1306,1050 1306,1273'),
('southeast-corridor','t692c4','b','1306,1273 1318,1273 1318,1267 1357,1267 1389,1235 1395,1235 1395,1241 1408,1241'),
('southeast-hall','tb2021','b','1408,1241 1408,1152 1536,1152 1536,1280 1408,1280 1408,1255'),
('southeast-corridor','t899a7','b','1408,1255 1395,1255 1395,1261 1389,1261 1357,1293 1318,1293 1318,1287 1306,1287'),
('cross-hall','t7e306','b','1306,1287 1306,1308 1254,1308 1254,1050 1031,1050'),
('southwest-corridor','t29978','b','1031,1050 1031,1062 1037,1062 1037,1101 1069,1133 1069,1139 1063,1139 1063,1152'),
('southwest-hall','t830b0','b','1063,1152 1152,1152 1152,1280 1063,1280'),
('south-corridor','tf2140','b','1063,1280 1063,1293 1069,1293 1069,1299 1037,1331 1037,1421 928,1421 928,1415 915,1415'),
('south-chamber','t5f37b','b','915,1415 915,1440 851,1440 851,1376 915,1376 915,1401'),
('south-corridor','tded3a','b','915,1401 928,1401 928,1395 1011,1395 1011,1331 1043,1299 1043,1293 1049,1293 1049,1280'),
('southwest-hall','t0f5b2','b','1049,1280 1024,1280 1024,1152 1049,1152'),
('southwest-corridor','t06b62','b','1049,1152 1049,1139 1043,1139 1043,1133 1011,1101 1011,1062 1017,1062 1017,1050'),
('cross-hall','t0891f','b','1017,1050 998,1050 998,998 1254,998 1254,775'),
('northwest-corridor','t44b41','b','1254,775 1242,775 1242,781 1203,781 1171,813 1165,813 1165,807 1152,807'),
('northwest-hall','t7e0fc','b','1152,807 1152,896 1024,896 1024,871'),
('west-corridor','t0448f','b','1024,871 1011,871 1011,877 1005,877 973,909 800,909 800,903 787,903'),
('west-chamber','t024e5','b','787,903 787,928 723,928 723,905'),
('west-tunnel','t26a2b','n','723,905 708,913 698,914 674,911 660,916 655,927 655,937 660,965 663,992 661,1007 651,1027 637,1038 625,1043 611,1045 580,1042 547,1041 517,1030 501,1028 487,1030')]
for C in (A,B):
    for a,b in zip(C,C[1:]): assert a[3].split()[-1]==b[3].split()[0],(a,b)
# join wall pieces in the middle of the short straight side of a doorway, not at its corner
P=lambda s:tuple(map(int,s.split(',')))
for C in (A,B):
    for n in range(len(C)-1):
        a,b=C[n],C[n+1]
        if 'n' in (a[2],b[2]): continue
        x,y=a[3].split(),b[3].split()
        L=lambda s,t:abs(P(s)[0]-P(t)[0])+abs(P(s)[1]-P(t)[1])
        u,v=L(*x[-2:])in range(11,15),L(*y[:2])in range(11,15)
        assert u!=v,(a,b)
        s,q=(x[-2:] if u else y[:2]); m='%d,%d'%tuple((i+j)//2 for i,j in zip(P(s),P(q)))
        if u: x[-1]=m; y=[m]+y
        else: x.append(m); y[0]=m
        C[n]=a[:3]+(' '.join(x),); C[n+1]=b[:3]+(' '.join(y),)
def d(p,z=''): return 'M'+' L'.join(p)+z
def run(rs):
    o=[]
    for r in rs:
        for p in r[3].split():
            if not o or o[-1]!=p:o.append(p)
    return o
def sh(i,l,c,p,z=''): return f'<path id="{i}" class="{c}" data-layer="{l}" d="{d(p,z)}"/>'
g={}
g.setdefault('west-tunnel',[]).append(sh('floor-1','floor-L0','rm-f-floor_field',run([A[0]])+run([B[-1]]),' Z'))
g['west-tunnel'].append(sh('floor-2','context" data-covered="no','rm-f-floor_field','487,994 463,1003 448,1005 448,1042 463,1040 487,1030'.split(),' Z'))
g['halls']=[sh('floor-3','floor-L0','rm-f-floor_built',run(A[1:])+run(B[:-1]),' Z')]
g['north-corridor']=[sh('floor-4','context" data-covered="no','rm-f-floor_built','1136,627 1136,653 1096,653 1096,627'.split(),' Z')]
for a,i,k,p in A+B:
    g.setdefault(a,[]).append(sh('wall-'+i,'walls','rm-s-wall' if k=='n' else 'rm-s-wall_built',p.split()))
s=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n</svg>'
name=lambda a:a.replace('-',' ').capitalize()
body=''.join(f'<g id="{a}" data-name="{name(a)}">\n'+'\n'.join(x)+'\n</g>\n' for a,x in g.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
