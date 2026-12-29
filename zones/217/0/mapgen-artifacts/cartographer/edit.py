import re
p='out/drawing.svg'; s=open(p).read()
def d(i,new):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*'%re.escape(i),lambda m:m[1]+new,s); assert n==1,i
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%re.escape(i),'',s); assert n==1,i
def after(i,line):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*/>\n)'%re.escape(i),lambda m:m[1]+line+'\n',s); assert n==1,i
def tunnel(floor,a,A,b,B,ctx,end,extra=''):
    # A and B run from the mouth to the lid
    d(a,'M'+' L'.join(A)); d(b,'M'+' L'.join(B))
    d(floor,'M'+' L'.join(A+B[::-1])+' Z')
    if ctx: rm(ctx)
    after(b,f'<path id="{end}" data-layer="walls" class="rm-s-trail"{extra} d="M{A[-1]} L{B[-1]}"/>')
T=lambda x:x.split()
tunnel('floor-1','wall-td1679',T('768,493 760,490 756,482 756,480'),'wall-t9988e',T('768,499 764,499 752,494 750,491 748,480'),'floor-26','wall-201')
tunnel('floor-5','wall-t0dc54',T('608,877 605,877 590,884 588,896'),'wall-tf4319',T('608,884 600,886 596,895 596,896'),'floor-6','wall-202')
tunnel('floor-11','wall-t9d94e',T('556,1344 556,1342 554,1336 551,1333 544,1333'),'wall-t6fd5a',T('564,1344 562,1338 558,1328 556,1326 544,1324'),'floor-12','wall-203')
tunnel('floor-17','wall-t7a272',T('1216,1484 1223,1486 1231,1487 1236,1492 1237,1505'),'wall-tf5754',T('1216,1492 1225,1495 1227,1500 1227,1505'),'floor-18','wall-204')
tunnel('floor-100','wall-136',T('1364,653 1376,651'),'wall-137',T('1366,662 1376,660'),None,'wall-205',' data-unreached="1"')
d('ledge-126','M1140,1422 L1144,1425 L1148,1424 L1166,1426')
after('ledge-126','<path id="ledge-127" data-layer="walls" class="rm-s-wall" d="M1134,1431 L1136,1440 L1138,1452"/>')
open(p,'w').write(s)
