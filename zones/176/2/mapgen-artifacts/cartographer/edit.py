p='out/drawing.svg';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
L='746,870 752,874 758,883 765,899 773,909 779,917 791,931'.split()
i=t.index('<path id="floor-20"');j=t.index('/>',i)+2
hi='832,861 813,863 798,867 789,860 787,845 787,832 750,832 747,860'.split()+L+'800,928 818,928 832,932'.split()
lo=L+'764,948 750,934 738,916 730,898 719,887'.split()
d=lambda q:'M'+' L'.join(q)+' Z'
t=t[:i]+f'<path id="floor-20" class="rm-f-floor_field" data-layer="floor-L0" d="{d(hi)}"/>\n<path id="floor-22" class="rm-f-floor_field" data-layer="context" d="{d(lo)}"/>\n<path id="ledge-11" class="rm-s-wall" data-layer="walls" d="M{" L".join(L)}"/>'+t[j:]
r('L748,812 L750,832"/>','L748,812 L750,832 L747,860 L746,870"/>')
r('d="M832,932 L841,934','d="M791,931 L800,928 L818,928 L832,932 L841,934')
open(p,'w').write(t)
