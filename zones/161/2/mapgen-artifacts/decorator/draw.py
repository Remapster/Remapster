import subprocess
def add(g,x):
    r=subprocess.run(['./mgpy','svgq.py','add',g,x],capture_output=True,text=True)
    if r.returncode: print(g,x,r.stdout,r.stderr)
def flight(g,name,axis,a,b,s0,s1,step=5):
    d=[]
    for t in range(a,b+1,step):
        d.append(f'M{s0},{t} L{s1},{t}' if axis=='v' else f'M{t},{s0} L{t},{s1}')
    # one line per tread
    for i,p in enumerate(d,1):
        add(g,f'<path id="stair-{name}-{i}" class="rm-s-stair" data-layer="stairs" d="{p}"/>')
flight('ring','west-n','v',900,955,856,872)
flight('ring','west-s','v',1029,1084,856,872)
flight('ring','north','v',752,827,988,996)
flight('ring','south','v',1157,1232,988,996)
for k,(x0,x1) in enumerate([(854,867),(925,938),(1046,1059),(1117,1130)],1):
    flight('ring',f'tower-n{k}','v',790,802,x0+2,x1-2,4)
    flight('ring',f'tower-s{k}','v',1182,1194,x0+2,x1-2,4)
flight('middle-room','mid-n','v',948,956,963,971,4)
flight('middle-room','mid-s','v',1028,1036,963,971,4)
flight('keep-way','keep','h',753,828,988,996)
W='class="rm-s-building" data-layer="landmarks"'
add('ways-past',f'<path id="castle-wall-n" {W} d="M1158,682 L1158,949 L1178,966"/>')
add('ways-past',f'<path id="castle-wall-s" {W} d="M1158,1306 L1158,1035 L1178,1018"/>')
add('ways-past',f'<path id="castle-wall-mid-n" {W} d="M1178,979 L1178,986"/>')
add('ways-past',f'<path id="castle-wall-mid-s" {W} d="M1178,998 L1178,1005"/>')
