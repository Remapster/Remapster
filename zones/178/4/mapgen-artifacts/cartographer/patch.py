s=open('scratch/build.py').read()
a=s.index("('oval-hall-a'"); b=s.index("('round-hall-stone'")
new='''('oval-hall-a','Oval hall with doors to a corridor and a bend',
  [(1,f'M874,762 {Q(832,768,"NE",(874,762),(832,706))} {Q(832,768,"NW",(832,706),(790,759))} L784,759 L784,777 L790,777 {Q(832,768,"SW",(790,777),(826,830))} L838,830 {Q(832,768,"SE",(838,830),(874,774))} Z')],
  [('wall',f'M874,762 {Q(832,768,"NE",(874,762),(832,706))} {Q(832,768,"NW",(832,706),(790,759))} L784,759 L784,777 L790,777 {Q(832,768,"SW",(790,777),(826,830))}'),('wall',f'M838,830 {Q(832,768,"SE",(838,830),(874,774))}')]),
('oval-hall-b','Oval hall between two corridors',
  [(1,f'M1222,962 {Q(1216,1024,"NE",(1222,962),(1258,1015))} L1264,1015 L1264,1033 L1258,1033 {Q(1216,1024,"SE",(1258,1033),(1216,1086))} {Q(1216,1024,"SW",(1216,1086),(1174,1030))} L1174,1018 {Q(1216,1024,"NW",(1174,1018),(1210,962))} Z')],
  [('wall',f'M1222,962 {Q(1216,1024,"NE",(1222,962),(1258,1015))} L1264,1015 L1264,1033 L1258,1033 {Q(1216,1024,"SE",(1258,1033),(1216,1086))} {Q(1216,1024,"SW",(1216,1086),(1174,1030))}'),('wall',f'M1174,1018 {Q(1216,1024,"NW",(1174,1018),(1210,962))}')]),
'''
s=s[:a]+new+s[b:]
s=s.replace("areas=[",'''def Q(cx,cy,quad,p,q):
    """a corner of an oval hall, from p to q: straight side, curve, flat end"""
    sx=1 if 'E' in quad else -1; sy=1 if 'S' in quad else -1
    side=(cx+sx*42,cy+sy*16); cap=(cx+sx*8,cy+sy*62); c1=(cx+sx*42,cy+sy*36); c2=(cx+sx*26,cy+sy*62)
    f=lambda t:f'{t[0]},{t[1]}'
    if p[0]==side[0]: return f'L{f(side)} C{f(c1)} {f(c2)} {f(cap)} L{f(q)}'
    return f'L{f(cap)} C{f(c2)} {f(c1)} {f(side)} L{f(q)}'
areas=[''',1)
open('scratch/build.py','w').write(s)
