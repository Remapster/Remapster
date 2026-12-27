s=open('scratch/build.py').read()
seg=open('scratch/segs.py').read()
# 1. walls from the measured edge, no rounding
new='''
import contextlib,io
raw={}
def load():
    src=open('scratch/segs.py').read().replace("print('SEG',len(seg),len(s)); print(' '.join('%d,%d'%(round(x),round(y)) for x,y in s))","OUT.append(seg)")
    ns={'OUT':[],'__name__':'x'}; exec(src,ns); return ns['OUT'],ns['rdp']
OUT,rdp=load()
# notches at the two clefts, a floor nook under a rock ledge, slivers
DROP=[(723.5,933,731,937.5),(1297,997,1306,1002),(1129,1236,1156,1238),(1321,1131,1326,1139),(784,1059,789,1062)]
def edge(seg,a=None,b=None):
    p=[q for q in seg if not any(x0<=q[0]<=x1 and y0<=q[1]<=y1 for x0,y0,x1,y1 in DROP)]
    n=lambda t:min(range(len(p)),key=lambda i:(p[i][0]-t[0])**2+(p[i][1]-t[1])**2)
    i=n(a)if a else 0; j=n(b)if b else len(p)-1
    r=[(round(x),round(y)) for x,y in rdp(p[i:j+1],TOL)]
    if a:r[0]=a
    if b:r[-1]=b
    return [q for k,q in enumerate(r) if k==0 or q!=r[k-1]]
TOL=1.9
S1,S2,S3,S4,S5,S6,S7,N1,N2=OUT
den=[q for q in W['e2'] if 1345<q[0]<1402 and 1100<q[1]<1142]
W['w1']=edge(S1,None,(755,1062)); W['w2']=edge(S2,(757,1047),(1006,1129)); W['e1']=edge(S2,(1006,1129))
W['e2']=edge(S3,None,(1328,1129))+den+edge(S3,(1328,1109))
W['e3']=edge(S4); W['e4']=edge(S5); W['e5']=edge(S6,None,(1005,1113)); W['w3']=edge(S6,(1005,1113)); W['w4']=edge(S7)
W['n1']=edge(N1); W['n2']=edge(N2)
PITS={'north-cave':["1014,559 1018,559 1016,566 1010,569 1005,571 1007,567 1012,563","1030,557 1033,558 1036,563 1041,566 1042,571 1038,569 1033,568 1031,562","950,623 954,623 952,630 946,633 941,635 943,631 948,627","943,645 950,648 952,654 955,659 951,658 946,653 942,650"],
'west-caves':["943,1157 950,1160 952,1166 955,1171 951,1170 946,1165 942,1162"],
'east-caves':["1413,1005 1416,1005 1420,1011 1425,1013 1426,1019 1422,1017 1417,1016 1415,1010"]}
import sys
if 'mock' in sys.argv:
    PITS['west-caves'].append("726,925 733,926 734,930 732,938 727,939 725,938 727,932")
    PITS['east-caves'].append("1302,989 1309,990 1310,994 1308,1002 1303,1003 1301,1002 1303,996")
PITS={k:[P(q) for q in v] for k,v in PITS.items()}
def cw(p,sign):
    a=sum(x*v-u*y for (x,y),(u,v) in zip(p,p[1:]+p[:1])); return p if a*sign>0 else p[::-1]
'''
i=s.index('import math\ndef soft'); j=s.index('led=P(')
s=s[:i]+new.lstrip('\n')+s[j:]
s=s.replace('''d="{D(p," Z")}"/>\\n'
    for k,w in''','''d="{D(cw(p,1)," Z")}{"".join(" "+D(cw(q,-1)," Z") for q in PITS[a])}"/>\\n'
    for k,w in''')
s=s.replace("    s+='</g>\\n'","""    for q in PITS[a]:
        np+=1; s+=f'<path id="wall-{np}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{D(q," Z")}"/>\\n'
    s+='</g>\\n'""").replace("\nn=0\n","\nn=0; np=1\n")
# 2. keep every id of r0
s=s.replace('def tid(w,k=None):','''IDS=dict(n1='wall-ta001b',n2='wall-t8c48c',w1='wall-tdadaf',w2='wall-t70a1e',w3='wall-t6f365',w4='wall-t1b0a9',e1='wall-te75e5',e2='wall-t696de',e3='wall-t59d54',e4='wall-1',e5='wall-t6f365.1')
def tid(w,k=None):
    return IDS[k]''')
open('scratch/build1.py','w').write(s)
