import re
f='out/decor.svg'; s=open(f).read()
def soft(pts):
    p=[(866+x/8,985+y/8) for x,y in pts]
    r=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    m=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(p,p[1:]+p[:1])]
    d='M%s,%s'%(r(m[-1][0]),r(m[-1][1]))
    for q,e in zip(p,m): d+=' Q%s,%s %s,%s'%tuple(map(r,(*q,*e)))
    return d+' Z'
main=[(316,185),(338,155),(375,143),(470,141),(494,162),(507,210),(497,255),(468,285),(470,328),(522,377),(605,382),(645,372),(685,374),(706,400),(704,438),(678,455),(618,454),(612,420),(590,400),(555,396),(528,415),(522,440),(534,475),(531,535),(538,570),(510,585),(484,570),(487,538),(508,515),(505,465),(470,420),(468,385),(440,345),(417,320),(418,295),(395,273),(362,272),(318,238)]
west=[(278,360),(300,346),(350,349),(362,370),(382,385),(372,403),(340,402),(328,422),(285,428),(280,400)]
east=[(588,190),(602,176),(630,172),(642,149),(682,150),(685,198),(640,202),(625,193),(595,197)]
new={'dark-ground':soft(main),'dark-ground-west':soft(west),'dark-ground-east':soft(east),
'tube-east-inside':'M948,1048 L966,1048 L978,1050 L989,1051 L989,1062 L978,1063 L966,1064 L948,1064 L949,1056 Z'}
for i,d in new.items():
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
w='<path id="tube-west-inside" data-layer="decorations" class="rm-f-paper" d="M878,1049 L886,1048 L908,1048 L912,1049 L911,1056 L912,1063 L908,1064 L886,1064 L878,1063 Z"/>\n'
s=s.replace('<path id="tube-east-inside"',w+'<path id="tube-east-inside"')
a='x="821" y="850" width="112" height="40" transform="rotate(-90 865 871)"'
assert a in s
s=s.replace(a,'x="836.4" y="858.35" width="72.8" height="26" transform="rotate(-90 865 872)"')
open(f,'w').write(s)
