s=open('scratch/draw.py').read()
s=s.replace("M(e,'ledge-t05ee7',left_s,rot); M(e,'ledge-tf495c',left_n,rot)  # turned half round","ME=lambda p:(1984-p[0],p[1]+64)  # the east arena is the west one mirrored\nM(e,'ledge-t05ee7',left_s,ME); M(e,'ledge-tf495c',left_n,ME)")
s=s.replace("G={}\ndef put","""def merge(ids,keep):
    ix=[k for k,e in enumerate(ext) if e and e[1] in ids]; pts=[]
    for k in ix: pts+=ext[k][2].split()[1 if pts else 0:]
    ext[ix[0]]=(ext[ix[0]][0],keep,' '.join(pts))
    for k in reversed(ix[1:]): del ext[k]
merge(['wall-t833eb','wall-te73da'],'wall-te73da')
merge(['wall-tbd9ae','wall-t82e42','wall-tbd634','wall-t273f2','wall-t67c77','wall-t14fb8'],'wall-t273f2')
G={}
def put""")
open('scratch/draw.py','w').write(s)
