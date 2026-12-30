import re,json
st=json.load(open('style/stencils.json')); st=st.get('stencils',st)
if isinstance(st,list): st={x['id']:x for x in st}
s=open('out/decor.svg').read()
assert 'rm-tree-giant"' not in s, 'already applied'
cax,cay=st['conifer']['anchor_px']; cw,ch=st['conifer']['size_px']
sc=[.86,.90,.84,.88,.83]
feet={}
def tree(m):
    t=m.group(0); n=int(re.search(r'tree-(\d+)',t).group(1))
    g=lambda a: float(re.search(r' %s="([\d.]+)"'%a,t).group(1))
    x,y,w,h=g('x'),g('y'),g('width'),g('height'); mir='scale(-1 1)' in t
    k=w/cw; fx=x+cax*k; fy=y+cay*k
    if mir: fx=float(re.search(r'translate\(([\d.]+)',t).group(1))-fx
    fx,fy=round(fx),round(fy); feet[n]=(fx,fy)
    K=sc[n%5]
    tr=f' transform="translate({2*fx} 0) scale(-1 1)"' if mir else ''
    return f'<use id="tree-{n}" data-layer="decorations" href="#rm-tree-giant" x="{fx-29.8*K:.1f}" y="{fy-119*K:.1f}" width="{54*K:.1f}" height="{121*K:.1f}"{tr}/>'
s,n=re.subn(r'<use id="tree-\d+"[^>]*/>',tree,s); assert n==20,n
s,n=re.subn(r'<path id="pit-\d"[^>]*/>\n?','',s); assert n==4,n
s=s.replace('M582 987L585 982L586 967L590 966L591 982L594 987L589 988Z','M582 987L585 982L586 976L590 975L591 982L594 987L589 988Z')
open('out/decor.svg','w').write(s); print('conifer anchor',cax,cay,feet)
