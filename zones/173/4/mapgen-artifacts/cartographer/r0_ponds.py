p='out/drawing.svg'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
sub(' data-pit="1"','',2)
# floor: outer edge now runs round each pond, so the two holes go
f0=s[s.index('<path id="floor-1"'):]; f0=f0[:f0.index('/>')]; f=f0
def r(a,b):
    global f
    assert f.count(a)==1,a; f=f.replace(a,b)
r(' M1018,917 L1029,917 L1035,929 L1034,942 L1037,948 L1032,952 L1015,952 L1006,937 L1009,923 Z','')
r(' M1018,968 L1030,968 L1041,979 L1041,987 L1039,998 L1032,1002 L1019,1003 L1013,995 L1014,980 L1011,972 Z','')
r('L1041,912 L1031,903 L1017,911 L1011,910','L1041,912 L1029,917 L1035,929 L1034,942 L1037,948 L1032,952 L1015,952 L1006,937 L1009,923 L1011,910')
r('L1011,1009 L1018,1017 L1030,1010 L1037,1010 L1041,1019','L1011,1009 L1019,1003 L1013,995 L1014,980 L1011,972 L1018,968 L1030,968 L1041,979 L1041,987 L1039,998 L1041,1019')
s=s.replace(f0,f)
# walls end on the rims
sub('L1041,912 L1031,903 L1017,911 L1011,910 L1007,900 L1000,895"','L1041,912 L1029,917"')
sub('d="M1000,895 L985,909','d="M1009,923 L1011,910 L1007,900 L1000,895 L985,909')
a='L1011,1009 L1018,1017 L1030,1010 L1037,1010 L1041,1019 '
i=s.index('<path id="wall-t39aa9"'); j=s.index('/>',i)+2; w=s[i:j]; assert w.count(a)==1
h,t=w.split(a)
s=s[:i]+h+'L1011,1009 L1019,1003"/>\n<path id="auto" class="rm-s-wall" data-layer="walls" d="M1039,998 L1041,1019 '+t+s[j:]
open(p,'w').write(s)
