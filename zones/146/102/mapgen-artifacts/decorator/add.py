import subprocess
def add(x): subprocess.run(['./mgpy','svgq.py','add','hollow' if x[1] else 'canyon',x[0]],check=True)
def st(i,h,ax,ay,w,hh,X,Y,k,area=1):
    add((f'<use id="{i}" data-layer="decorations" href="#rm-{h}" x="{X-ax*k:.1f}" y="{Y-ay*k:.1f}" width="{w*k:.1f}" height="{hh*k:.1f}"/>',area))
add(('<circle id="palm-trunk" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="860" cy="676" r="24"/>',1))
st('palm-big','palm',24,50,48,52,860,690,1.1)
st('palm-shelf-1','palm',24,50,48,52,660,696,.9)
st('palm-shelf-2','palm',24,50,48,52,690,718,.9)
for n,(X,Y,k,a) in enumerate([(764,502,1,1),(788,506,.92,1),(822,694,.95,1),(842,716,1.05,1),(878,718,1,1),(894,692,.92,1),(1042,646,1,0),(1076,642,.92,0)],1):
    st(f'tuft-{n}','tuft',12,15,24,16,X,Y,k,a)
