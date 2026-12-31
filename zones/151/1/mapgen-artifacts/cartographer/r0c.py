p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# F004: door steps, floor and walls
r('L1126,1043 L1178,1043 L1178,1008','L1126,1043 L1180,1043 L1180,1039 L1178,1039 L1178,1008')
r('L1190,1008 L1190,1043 L1194,1043','L1190,1008 L1190,1039 L1188,1039 L1188,1043 L1194,1043')
r('d="M1178,1043 L1178,1008','d="M1180,1043 L1180,1039 L1178,1039 L1178,1008')
r('d="M1200,998 L1190,1008 L1190,1043"','d="M1200,998 L1190,1008 L1190,1039 L1188,1039 L1188,1043"')
# statue-rock-ledge: shared end points on the hall's wall, floor and wall
r('L923,1048 L927,1043','L923,1048 L924,1047 L927,1043')
r('L927,1043 L923,1048','L927,1043 L924,1047 L923,1048')
r('L927,1069 L923,1064','L927,1069 L924,1065 L923,1064')
r('L923,1064 L927,1069','L923,1064 L924,1065 L927,1069')
r('<path id="wall-8"','<path id="ledge-statue" class="rm-s-wall" data-layer="walls" d="M924,1047 L931,1049 L936,1052 L939,1056 L936,1060 L931,1063 L924,1065"/>\n<path id="wall-8"')
open(p,'w').write(s)
