s=open('scratch/build.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r(",(1075,1066,1095,1085)]","]")
r("1003,556 1045,556 1045,552 1099,552","1003,556 1048,556 1048,552 1099,552",2)
r("'1048,552 1048,591'","'1048,556 1048,591'")
# balcony as wide as the corridor
r("1075,909 1030,909 1030,922 1043,922 1043,942 1005,942 1005,922 1018,922 1018,909 973,909","1075,909 1039,909 1039,942 1009,942 1009,909 973,909")
r("both('palace-hall','1009,909 1009,922','t0a737','tbbce2'); both('palace-hall','1009,922 1009,942','tf9aa9','t1d525',**H)\n","")
r("'1009,909 1018,909 1018,922 1005,922 1005,942 1043,942 1043,922 1030,922 1030,909 1039,909'","'1009,909 1009,942 1039,942 1039,909'")
r("988,942 1005,942'","988,942 1009,942'"); r("RI1='1005,922 ","RI1='1009,922 1005,922 "); r("988,935 1005,935'","988,935 1009,935'")
# smooth curves on the round lines
r("def wall(a,s,id=None,close=False,layer='walls',cls='rm-s-wall_built'):","""def smooth(s,a,b):
    p=P(s);o=f'M{p[0][0]},{p[0][1]}'
    ia=p.index(a) if a else 0; ib=p.index(b) if b else len(p)-1
    if ia>ib: ia,ib=ib,ia
    for i in range(1,len(p)):
        if ia<i<=ib:
            p0=p[max(i-2,ia)];p1=p[i-1];p2=p[i];p3=p[min(i+1,ib)]
            o+=f' C{round(p1[0]+(p2[0]-p0[0])/6)},{round(p1[1]+(p2[1]-p0[1])/6)} {round(p2[0]-(p3[0]-p1[0])/6)},{round(p2[1]-(p3[1]-p1[1])/6)} {p2[0]},{p2[1]}'
        else: o+=f' L{p[i][0]},{p[i][1]}'
    return o
def curve(a,s,id,x=None,y=None):
    add(a,f'<path id="wall-{id}" class="rm-s-wall_built" data-layer="walls" d="{smooth(s,x,y)}"/>')
def wall(a,s,id=None,close=False,layer='walls',cls='rm-s-wall_built'):""")
r("both('ring',RO,'t27ee1','td450f'); both('ring',RM,'t978b8','t5e197')","""for q,w,i,x,y in [(RO,0,'t27ee1',(966,714),(966,950)),(RO,1,'td450f',(966,714),(966,950)),(RM,0,'t978b8',(966,722),(966,944)),(RM,1,'t5e197',(966,722),(966,944))]:
    curve('ring',mir(q) if w else q,i,*[(2048-a,b) if w else (a,b) for a,b in (x,y)])""")
r("wall(S,'1083,644","curve(S,'1083,644"); r("wall(S,'1083,683","curve(S,'1083,683")
open('scratch/build.py','w').write(s)
