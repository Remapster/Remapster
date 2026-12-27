p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('L1069,1080 L1071,1084"','L1069,1080 L1072,1085 L1075,1088"')
r('L1073,1076 L1079,1104','L1073,1076 L1075,1088 L1079,1104',2)
r(' L1121,690 L1125,686 L1131,686 L1134,691','',2)
r(' L1006,1357 L1001,1361 L995,1361 L992,1356','',2)
r('L1170,891 L1160,894 L1160,899 L1170,902','L1170,896 L1170,902',2)
r('L1135,891 L1145,894 L1145,899 L1135,902','L1135,896 L1135,902')
r('L1135,902 L1145,899 L1145,894 L1135,891','L1135,902 L1135,896')
i=s.index('<path id="wall-tefec8"')
s=s[:i]+'''<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="M1135,896 L1145,896"/>
<path id="wall-2" class="rm-s-wall_built" data-layer="walls" d="M1170,896 L1160,896"/>
'''+s[i:]
open(p,'w').write(s)
