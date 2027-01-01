import re
p="out/decor.svg"; s=open(p,newline="").read()
st=[[(892,750),(901,748),(905,753),(902,760),(893,759)],
[(887,771),(892,768),(896,771),(896,778),(891,783),(887,780)],
[(899,771),(905,768),(905,779),(901,783),(898,777)],
[(888,789),(892,786),(895,789),(892,792)]]
m={"north":lambda x,y:(x,y),"northeast":lambda x,y:(x+256,y+126),"southeast":lambda x,y:(2048-x,2054-y)}
for k,f in m.items():
    for i,q in enumerate(st,1):
        d="M"+" L".join("%d,%d"%f(*a) for a in q)+" Z"
        s,n=re.subn(r'(id="rubble-%s-%d"[^>]* d=")[^"]*'%(k,i),lambda o:o.group(1)+d,s); assert n==1
open(p,"w",newline="").write(s)
