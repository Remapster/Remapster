import math,json
def d(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def mk(s,c=0):
    q=[tuple(map(float,x.split(',')))for x in s.split()]; return list(zip(q,q[1:]+(q[:1] if c else [])))
L={'wall':mk("1182,692 1163,696 1152,715 1157,734 1168,741 1154,765 1134,753 1120,777 1122,779 1119,785 1086,766 1049,829 1081,847"),
'corner':mk("1120,777 1129,783 1136,782 1150,762"),'east':mk("1200,759 1188,752 1174,776 1213,799 1193,834"),
'fount':mk("1092,799 1112,802 1115,822 1097,831 1083,817",1),
'hedge':mk("1087,772 1115,788 1112,794 1090,781 1066,823 1085,834 1082,840 1056,825",1),
'ring':mk("1044,625 1047,665 1055,697 1068,724 1083,743 1100,760 1120,777")}
def near(p,ks): return {k:round(min(d(p,*s)for s in L[k]),1) for k in ks}
for dot in [(1126,799),(1130,803),(1134,806),(1138,808)]:
  print(dot,near(dot,L))
  for bx in (970,980,990,995,1000,1005):
    a,b=dot,(bx,661)
    tip=min(d(p,a,b) for p in[(1115,788),(1112,794)]); cor=min(d(p,a,b)for p in[(1119,785),(1122,779)])
    # ring distance beyond wall: 
    r=min(d(q,a,b) for q in[(1055,697),(1068,724),(1083,743),(1100,760)])
    print('  bend',bx,'hedge tip %.1f corner %.1f ring %.1f angle %.0f'%(tip,cor,r,math.degrees(math.atan2(dot[1]-661,dot[0]-bx))))
