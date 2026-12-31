p='out/drawing.svg';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("L804,1142 L794,1142 L776,1157 L766,1145 L762,1135 L763,1128 L770,1118 L770,1104","L804,1142 L794,1142 L801,1134 L804,1126 L803,1118 L798,1114 L784,1113 L770,1114 L770,1104")
r("L804,1142 L794,1142 L776,1157 L766,1145 L762,1135 L763,1128 L770,1118\"","L804,1142 L794,1142\"")
r('d="M770,1118 L770,1104','d="M770,1114 L770,1104')
r('<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="M770,1114 L784,1113 L798,1114 L803,1118"/>\n','<path id="pit-west" class="rm-s-wall" data-layer="walls" data-pit="1" d="M770,1114 L784,1113 L798,1114 L803,1118 L804,1126 L801,1134 L794,1142 L776,1157 L766,1145 L762,1135 L763,1128 L770,1118 Z"/>\n')
r('<path id="ledge-2" class="rm-s-wall" data-layer="walls" d="M794,1142 L801,1134 L810,1129"/>\n','')
open(p,'w').write(s)
