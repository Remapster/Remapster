p='out/drawing.svg'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L1249,1089 L1260,1064 L1266,1059 L1280,1063 L1280,1049 L1257,1048 L1250,1029','L1249,1089 L1260,1064 L1255,1057 L1257,1048 L1250,1029')
r('L1249,1089 L1260,1064 L1266,1059 L1280,1063"/>','L1249,1089 L1260,1064 L1255,1057 L1257,1048"/>')
r('d="M1280,1049 L1257,1048 L1250,1029','d="M1257,1048 L1250,1029')
i=s.index('<path id="floor-2"'); j=s.index('\n',i)+1
s=s[:i]+s[j:]
open(p,'w').write(s)
