p='out/drawing.svg'
s=open(p,encoding='utf-8').read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a))
    s=s.replace(a,b)
r('M912,761 L913,771"','M912,761 L913,771 L910,773 L910,778 L916,781"',1)
r("L790,934 L796,939 L799,946 L809,959","L783,941 L791,946 L798,950 L809,959",2)
r('L768,941 L776,941 L778,947','L768,941 L775,941 L778,947',1)
r('L778,947 L776,941 L768,941','L778,947 L775,941 L768,941',1)
open(p,'w',encoding='utf-8').write(s)
