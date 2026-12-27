import re,json
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<style id="rm-tokens">.*?</style>',lambda m:'<style id="rm-tokens">\n'+open('style/tokens.css').read().strip()+'\n</style>',s,flags=re.S)
for i in ('gate-hut-west-fill','gate-hut-east-fill'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
setd('gate-hut-west','M930,1481 L918,1484 M910,1494 L905,1506 M926,1510 L930,1508 M938,1501 L941,1497')
setd('gate-hut-east','M1182,1480 L1196,1482 M1203,1494 L1209,1506 M1188,1508 L1185,1507 M1177,1500 L1173,1493')
setd('pond-den-west-edge','M688,1491 L678,1488 L676,1496 L678,1503 L683,1510 L687,1510')
open(p,'w').write(s)
