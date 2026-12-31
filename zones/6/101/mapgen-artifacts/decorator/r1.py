import re
exec(open('scratch/build.py').read().split('snow=[')[0].replace('tint=sys.argv[1]',''))
t=open('out/decor.svg').read()
t=re.sub(r'<(path|circle) id="snow-\d+"[^>]*/>\n?','',t)
S={1:[(751,1078),(757,1072),(764,1075),(766,1083),(760,1089),(753,1087)],
2:[(1282,735),(1286,728),(1293,727),(1298,735),(1294,743),(1286,742)],
3:[(1127,1117),(1133,1111),(1140,1116),(1138,1124),(1130,1124)]}
for i,P in S.items():
    t,n=re.subn(r'(id="spike-%d"[^>]*? d=")[^"]*'%i,lambda m:m[1]+curve(P),t);assert n==1
open('out/decor.svg','w').write(t)
