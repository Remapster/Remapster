import re
p='out/drawing.svg'; s=open(p).read(); css=open('style/tokens.css').read()
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+css.strip()+'\n'+m[2],s,flags=re.S)
def el(i): return re.search(r'<path id="%s"[^>]*/>\n'%re.escape(i),s)[0]
def setd(i,d=None,cls=None,layer=None,new=None):
    global s
    o=n=el(i)
    if d: n=re.sub(r' d="[^"]*"',' d="%s"'%d,n)
    if cls: n=re.sub(r'class="[^"]*"','class="%s"'%cls,n)
    if layer: n=re.sub(r'data-layer="[^"]*"','data-layer="%s"'%layer,n)
    if new: n=n.replace('id="%s"'%i,'id="%s"'%new)
    s=s.replace(o,n)
def mir(d):
    def f(m):
        if m[1]=='A':
            r,fl,x,y=re.match(r'A(\S+) 0 (\d \d) (\d+),(\d+)',m[0]).groups()
            a,b=fl.split(); return 'A%s 0 %s %d %d,%s'%(r,a,1-int(b),1984-int(x),y)
        return m[1]+'%d,%s'%(1984-int(m[2]),m[3])
    return re.sub(r'(A)\S+ 0 \d \d \d+,\d+|([ML])(\d+),(\d+)',
      lambda m: f(re.match(r'(A)',m[0])) if m[1] else m[2]+'%d,%s'%(1984-int(m[3]),m[4]),d) if 'A' not in d else ' '.join(
      ('Z' if t=='Z' else mt(t)) for t in re.findall(r'A\S+ 0 \d \d \S+|[ML]\S+|Z',d))
def mt(t):
    if t[0]=='A':
        r,a,b,c,xy=t[1:].split(); x,y=xy.split(','); return 'A%s %s %s %d %d,%s'%(r,a,b,1-int(c),1984-int(x),y)
    x,y=t[1:].split(','); return '%s%d,%s'%(t[0],1984-int(x),y)
def add(group,layer,i,d,cls,first=True):
    global s
    n='<path id="%s" class="%s" data-layer="%s"%s d="%s"/>\n'%(i,cls,layer,' fill-rule="evenodd"' if 'floor' in layer else '',d)
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%group,lambda m:m[1]+n,s)
B='rm-f-floor_built'; F='rm-f-floor_field'; N='rm-s-wall'; W='rm-s-wall_built'
# north corridor: the low floor past the ledge is on this map, the way on is 32 px
setd('floor-1','M986,576 L998,576 L998,657 L986,657 Z')
setd('floor-2','M986,544 L998,544 L998,576 L986,576 Z')
setd('wall-t44d77','M986,576 L986,656',new='wall-9'); setd('wall-t8023c','M998,576 L998,656',new='wall-10')
# arena
sw=[(913,749),(914,753),(922,754),(926,759),(924,765),(919,769),(925,780),(936,780),(940,784),(939,790),(937,794),(943,799),(949,804),(955,799),(960,798),(963,801),(964,811),(975,814),(986,816)]
P=lambda q:' '.join('L%d,%d'%a for a in q)
se=[(1984-x,y) for x,y in sw]
butt=['M958,671 L962,690 L968,695 L971,687 L975,684 L968,668 Z','M941,684 L952,697 L957,700 L960,697 L950,676 Z','M935,690 L950,702 L950,706 L946,706 L940,703 L932,695 Z']
ch='M976,781 L982,781 L982,814 L976,814 Z'
setd('floor-3','M913,749 A80,80 0 1 1 1071,749 '+P(se[1:])+' '+P(sw[::-1][:-1])+' Z '+' '.join([ch,mir(ch)]+butt+[mir(b) for b in butt]),F)
setd('wall-t78869','M913,749 A80,80 0 1 1 1071,749')
s=s.replace(el('wall-t78869'),el('wall-t78869')+''.join('<path id="%s" class="%s" data-layer="walls" d="M%s"/>\n'%(i,N,P(q)[1:]) for i,q in (('wall-t3090b',sw),('wall-11',se))))
for i,x in (('wall-t15382',976),('wall-1',982),('wall-2',1008),('wall-3',1002)): setd(i,'M%d,781 L%d,814'%(x,x))
# laid floor on it
add('north-terrace','floor-L1','floor-18','M966,660 A80,80 0 0 1 1018,660 L1018,671 A26,26 0 0 1 966,671 Z',B)
add('north-terrace','floor-L0','floor-19','M986,656 L998,656 L998,717 L986,717 Z',B)
ring='M913,749 A80,80 0 0 1 966,660 L966,671 A70,70 0 0 0 931,701 L926,706 L926,708 L933,708 L933,740 L931,744 L927,747 L917,747 Z'
br='M933,733 L971,733 L971,740 L933,740 Z'
sp='M975,749 L963,761 L956,761 L952,765 L952,771 L956,775 L962,775 L966,771 L966,766 L979,753 Z'
for g,k,m in (('west-ramp',20,lambda d:d),('east-ramp',22,mir)):
    add(g,'floor-L1','floor-%d'%(k+1),m(br),B); add(g,'floor-L0','floor-%d'%k,m(ring),B)
add('middle-platform','floor-L1','floor-25',sp,B); add('middle-platform','floor-L1','floor-26',mir(sp),B)
add('middle-platform','floor-L0','floor-27','M977,761 L1007,761 L1011,765 L1011,778 L1008,781 L996,781 L996,773 L988,773 L988,781 L976,781 L973,778 L973,765 Z',B)
add('middle-platform','floor-L0','floor-24','M986,716 A21,21 0 0 0 971,733 L971,740 A21,21 0 0 0 988,757 L988,761 L996,761 L996,757 A21,21 0 0 0 1013,740 L1013,733 A21,21 0 0 0 998,716 Z',B)
for i in 'ledge-t4c67d ledge-t8f277 ledge-3 ledge-t173c2 ledge-tf628e ledge-ta96d5'.split(): setd(i,cls=N)
# trap room over the corridor
setd('floor-4','M986,815 L998,815 L998,874 L986,874 Z'); setd('floor-5',layer='floor-L1')
open(p,'w').write(s)
