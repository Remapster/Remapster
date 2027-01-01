s=open('scratch/draw.py').read()
s=s.replace("add('stands','walls',W,'wall-rim',d(rim))","""i=[n for n,p in enumerate(rim) if p==rot(RIMB[2],0)][0]
# the rim runs on over the lower way as the outer edge of the bar
add('stands','walls',W,'wall-t2018f',d(rim[:i+1]+[oL]))
""".replace("rim[:i+1]","rim[:0]+rim")) if 0 else s
# sector 0 begins right after the north-east arch: rim point before it is the end of sector 5
s=s.replace("add('stands','walls',W,'wall-rim',d(rim))","""i=rim.index(rot(RIMA[0],0))
add('stands','walls',W,'wall-rim-a',d(rim[:i]+[oU]))
add('stands','walls',W,'wall-rim-b',d([oL]+rim[i:]))
add('stands','walls',W,'ledge-bar-outer',d([oU,oL]))""")
s=s.replace("s=open('drawing.svg')","""import itertools
cnt={'wall':itertools.count(1),'floor':itertools.count(1),'ledge':itertools.count(1)}
def ren(m):
    i=m.group(1)
    if re.fullmatch(r'wall-t[0-9a-f]{5}',i): return m.group(0)
    if i.endswith('-under'): return f'id="{i[:-6]}.1"'
    k=i.split('-')[0]; n=f'{k}-{next(cnt[k])}'; print(n,'=',i); return f'id="{n}"'
for ar in ('stands','arena','south-way','north-east-way','pillars'): out[ar]=[re.sub(r'(?<= )id="([^"]+)"',ren,x) for x in out[ar]]
s=open('drawing.svg')""")
open('scratch/draw.py','w').write(s)
