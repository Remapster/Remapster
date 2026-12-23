s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("1839,892 1892,892 1884,866 1874,852 1874,842","1839,892 1880,892 1876,866 1874,842")
r("G=[]\n","""G=[]
def merge(rows,groups):
    m=dict(rows); out=[]; gone=set()
    for ids in groups:
        pts=P(m[ids[0]])
        for i in ids[1:]:
            q=P(m[i]); assert q[0]==pts[-1],i
            pts+=q[1:]
        out.append((ids[-1] if ids[0] in('wall-1','wall-2') else ids[0],' '.join('%d,%d'%p for p in pts))); gone|=set(ids)
    return out+[x for x in rows if x[0] not in gone]
""")
r("[w(i,s) for k in W for i,s in W[k]]","[w(i,s) for i,s in merge([x for k in W for x in W[k]],[['wall-t4a542','wall-tc34c8','wall-t23c39'],['wall-tc2017','wall-taf67b'],['wall-te35af','wall-1'],['wall-2','wall-tf4e81'],['wall-tda94c','wall-t7e9a7','wall-t34c56']])]")
r("[w(i,s) for i,_,s in L]","[w(i,s) for i,s in merge([(i,s) for i,_,s in L],[['ledge-t53f1c','ledge-tbea17','ledge-t3e769','ledge-tc3a74','ledge-t65857'],['ledge-7','ledge-6','ledge-t838a3']])]")
open('scratch/build.py','w').write(s)
