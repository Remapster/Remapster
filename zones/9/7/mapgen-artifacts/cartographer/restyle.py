import re
p='out/drawing.svg'; s=open(p).read()
tok=dict(re.findall(r'^\.(rm-[\w-]+)(\{.*\})',open('style/tokens.css').read(),re.M))
s=re.sub(r'^\.(rm-[\w-]+)\{.*\}$',lambda m:'.'+m[1]+tok[m[1]],s,flags=re.M)
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# passage: 32 px, open way
r('L930,851 L930,877 L877,877 L877,966 Z','L928,851 L928,877 L877,877 L877,966 Z')
r('data-layer="context" d="M930,851 L960,851 L960,877 L930,877 Z"','data-layer="context" data-covered="no" d="M928,851 L960,851 L960,877 L928,877 Z"')
r('L851,851 L930,851"','L851,851 L928,851"'); r('L877,877 L930,877"','L877,877 L928,877"')
# openings: ends 1 px back, for the width of the line's square end
for a,b in [('M890,997 ','M890,998 '),('L859,966"','L858,966"'),('M869,966 ','M870,966 '),('L890,987"','L890,986"'),
 ('M890,1061 ','M890,1062 '),('L890,1051"','L890,1050"'),('M997,890 ','M998,890 '),('L987,890"','L986,890"'),
 ('M1051,890 ','M1050,890 '),('L1061,890"','L1062,890"'),('L1082,923"','L1082,922"'),('M1082,933 ','M1082,934 '),
 ('M1082,1189 ','M1082,1190 '),('L1082,1179"','L1082,1178"')]: r(a,b)
# round hall: shorter arcs, so that it stays round
r('A58,58 0 0 1 1043,969','A58,58 0 0 1 966,1024 A58,58 0 0 1 982,984 A58,58 0 0 1 1024,966 A58,58 0 0 1 1043,969',2)
r('A58,58 0 1 1 982,1064','A58,58 0 0 1 1082,1024 A58,58 0 0 1 1066,1064 A58,58 0 0 1 1024,1082 A58,58 0 0 1 982,1064',2)
open(p,'w').write(s)
