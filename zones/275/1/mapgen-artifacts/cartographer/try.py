import re,subprocess,sys
base=open('scratch/base.svg',encoding='utf-8').read()
def setd(s,i,d):
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i; return s
def add(s,after,i,d):
    s,n=re.subn(r'(<path id="%s"[^>]*/>)'%after,lambda m:m[1]+'\n<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'%(i,d),s); assert n==1; return s
def drop(s,i): 
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1; return s
V={}
# A: jamb belongs to the outer piece, like the chamber mouths
a=setd(base,'wall-td21ae','M1235,929 L1235,883 L1348,883'); a=setd(a,'wall-5','M1348,885 L1348,883 L1352,883')
a=setd(a,'wall-tcbfd7','M1253,929 L1253,901 L1348,901'); a=setd(a,'wall-6','M1348,899 L1348,901 L1352,901')
a=setd(a,'wall-1','M943,899 L943,911 L930,937 L930,985 L914,1001')
V['A']=a
# B: corridor wall runs through, jamb a piece of its own
b=drop(drop(base,'wall-5'),'wall-6')
b=setd(b,'wall-td21ae','M1235,929 L1235,883 L1352,883'); b=setd(b,'wall-tcbfd7','M1253,929 L1253,901 L1352,901')
b=add(b,'wall-td21ae','wall-5','M1348,883 L1348,885'); b=add(b,'wall-tcbfd7','wall-6','M1348,901 L1348,899')
b=setd(b,'wall-2','M803,1039 L816,1039 L841,1026 L889,1026 L905,1010')
V['B']=b
# C: old lengths, to see what survives
c=setd(base,'wall-td21ae','M1235,929 L1235,883 L1348,883 L1348,886'); c=setd(c,'wall-tcbfd7','M1253,929 L1253,901 L1348,901 L1348,898')
c=setd(c,'wall-1','M943,899 L943,911 L930,937 L930,985 L914,1001'); c=setd(c,'wall-2','M803,1039 L816,1039 L841,1026 L889,1026 L905,1010')
V['C']=c
d=setd(V['B'],'wall-1','M943,899 L943,911 L930,937 L930,985 L916,999')
V['D']=add(d,'wall-1','wall-16','M916,999 L915,1000')
e=setd(V['B'],'wall-ta7180','M917,998 L933,1014 L933,1157 L887,1157')
e=setd(e,'wall-5','M1348,883 L1348,886'); e=setd(e,'wall-6','M1348,901 L1348,898')
V['E']=setd(e,'floor-18','M915,996 L933,1014 L933,1157 L887,1157 L887,1139 L915,1139 L915,1024 L901,1010 Z')
ids='wall-1wall-2 wall-t83411 wall-ta7180 wall-td21ae wall-tcbfd7 wall-5 wall-6 wall-t44d06'.split()
V['H']=setd(setd(V['E'],'wall-5','M1348,882 L1348,885'),'wall-6','M1348,902 L1348,899')
f=setd(setd(V['E'],'wall-5','M1348,883 L1352,883'),'wall-td21ae','M1235,929 L1235,883 L1346,883 L1348,883 L1348,885')
f=setd(setd(f,'wall-6','M1348,901 L1352,901'),'wall-tcbfd7','M1253,929 L1253,901 L1346,901 L1348,901 L1348,899')
V['F']=f
V['U']=setd(setd(V['E'],'wall-5','M1348,883 L1348,885 L1349,885 L1349,883'),'wall-6','M1348,901 L1348,899 L1349,899 L1349,901')
for k in sys.argv[1:]:
    open('out/drawing.svg','w',encoding='utf-8').write(V[k])
    print('==',k,subprocess.run(['./mg','compose','275/1','--preview'],capture_output=True,text=True).stdout.strip()[-300:])
    m=open('preview/map.svg',encoding='utf-8').read()
    for i in ids:
        for t in re.findall(r'<path[^>]*id="%s(?:[.-][^"]*)?"[^>]*>'%i,m):
            d=re.search(r' d="([^"]*)"',t)[1]
            print(i,' '.join('%g,%g'%(float(x)*4,float(y)*4) for x,y in re.findall(r'([\d.]+),([\d.]+)',d))[:160])
