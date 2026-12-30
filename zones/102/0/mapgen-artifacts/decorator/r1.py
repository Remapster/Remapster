import re
A=[('d5',548,703,180,.45),('c6',442,735,-28,.4),('f6',699,742,5,.45),('f7',744,900,-86,.4),('h8',997,964,-91,.55),('d8',540,1028,8,.4),('e8',685,1038,135,.4),('g10',958,1275,90,.35),('j6',1243,737,-8,.5),('j7',1392,847,-139,.4),('k7',1515,805,-84,.5),('l10',1469,1307,90,.32),('k11',1433,1400,13,.3)]
s=open('scratch/decor.r0.svg').read()
def mv(t,dx,dy):
    global s
    def f(m):
        r=m[0]
        r=re.sub(r' x="([\d.]+)"',lambda k:' x="%.1f"'%(float(k[1])+dx),r); r=re.sub(r' y="([\d.]+)"',lambda k:' y="%.1f"'%(float(k[1])+dy),r)
        # a mirrored tree turns about twice its middle
        w=float(re.search(r' width="([\d.]+)"',r)[1]); x=float(re.search(r' x="([\d.]+)"',r)[1])
        return re.sub(r'translate\([\d.]+ 0\)','translate(%g 0)'%round(2*x+w,1),r)
    s,n=re.subn(r'<use id="%s"[^>]*>'%t,f,s); assert n==1
mv('tree-31',4,6); mv('tree-46',5,1); mv('tree-51',-5,5); mv('tree-54',-5,0); mv('tree-45',-12,-4)
u=''.join(f'<use id="one-way-{n}" data-layer="decorations" href="#rm-one-way" x="{x-44*k:g}" y="{y-21*k:g}" width="{112*k:g}" height="{40*k:g}" transform="rotate({a} {x} {y})"/>\n' for n,x,y,a,k in A)
i=s.index('<g id="ledges"'); j=s.index('</g>',i); s=s[:j]+u+s[j:]
open('out/decor.svg','w').write(s)
