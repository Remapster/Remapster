import re
p='out/drawing.svg'; s=open(p).read()
def path(i,f):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%i,s); assert m,i
    n=f(m[2]); assert n!=m[2],i
    s=s[:m.start(2)]+n+s[m.end(2):]
def rep(a,b):
    def f(d): assert d.count(a)==1,(a,d.count(a)); return d.replace(a,b)
    return f
for g in ['lufaise-way','safehold-way','safehold-way-east','sacrarium-way','swirling-vortex','e7-hut','j11-hut']:
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1,g
cove="L1403,860 L1419,856 L1424,850 L1433,837 L1435,830 L1440,826 L1450,829 L1467,825 L1474,827 L1478,831 L1476,836 L1464,839 L1457,843 L1447,859 L1445,867 L1439,870 L1418,867 L1400,870"
# K-7: the cove, one wall round it from wall-17 to wall-18
path('floor-5',rep('L1387,858 L1387,868','L1387,858 '+cove+' L1387,868'))
path('wall-17',lambda d:d+' '+cove+' L1387,868')
# K-8
path('floor-5',rep('L1397,1048 L1388,1053','L1397,1056 L1388,1056 L1388,1053'))
path('wall-18',lambda d:rep('L1397,1048','L1397,1056 L1388,1056')(d))
path('wall-19',rep('M1388,1053','M1388,1056 L1388,1053'))
# G-7
path('floor-5',rep('L853,888 L843,887','L853,888 L853,896 L844,896 L843,887'))
path('wall-23',lambda d:d+' L853,896 L844,896')
path('wall-24',rep('M843,887','M844,896 L843,887'))
# K-10
path('floor-12',rep('L1417,1289 L1426,1289','L1417,1289 L1419,1280 L1428,1280 L1426,1289'))
path('wall-44',lambda d:d+' L1419,1280 L1428,1280')
path('wall-45',rep('M1426,1289','M1428,1280 L1426,1289'))
# H-4
path('floor-2',rep('L954,500 L954,492','L954,500 L960,500 L960,492 L954,492'))
path('wall-12',lambda d:d+' L960,500 L960,492')
path('wall-13',rep('M954,492','M960,492 L954,492'))
open(p,'w').write(s)
