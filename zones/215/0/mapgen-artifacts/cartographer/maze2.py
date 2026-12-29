from lib import *
E={a['id']:a for a in els()}
s=open(SVG).read()
def seg(i,a,b,new):
    """replace the vertices strictly between a and b (in path order) by new"""
    global s
    p,c=E[i]['subs'][0];n=len(p);assert len(E[i]['subs'])==1,i
    ia,ib=p.index(a),p.index(b);assert ia<ib,(i,ia,ib)
    q=p[:ia+1]+new+p[ib:]
    old,neu=shapely.Polygon(p).buffer(0),shapely.Polygon(q);assert neu.is_valid,i
    d='M'+' L'.join('%g,%g'%v for v in q)+(' Z' if c else '')
    s,k=re.subn(r'(<path id="%s" [^>]* d=")[^"]*'%i,lambda m:m.group(1)+d,s);assert k==1
    E[i]['subs'][0]=(q,c)
    return old,neu
F=poly(E['floor-200'])
def do(*r):
    global F
    o,n=r;F=F.union(o.difference(n).buffer(1.3)).difference(n)
    print('hill %.0f -> %.0f px2'%(o.area,n.area))
if __name__=='__main__':
    print(E['wall-518']['d']);print(E['wall-568']['d'][-700:]);print(E['wall-586']['d'])
