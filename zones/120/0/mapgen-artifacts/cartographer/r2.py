import re
P='out/drawing.svg';s=open(P).read()
def ed(i,pairs):
    global s
    a=re.search(r'<path id="%s"[^>]*>'%i,s)[0];b=a
    for x,y in pairs:
        assert b.count(x)==1,(i,x); b=b.replace(x,y)
    s=s.replace(a,b)
rock=[('L886,697 L875,693 L873,686 L867,685 L865,680','L885,698 L875,695 L872,693 L871,688 L867,686 L865,681')]
rev=[('865,680 L867,685 L873,686 L875,693 L886,697','865,681 L867,686 L871,688 L872,693 L875,695 L885,698')]
cl=[('L893,690 L887,692 L878,688 L869,666','L893,690 L887,692 L883,691 L879,688 L877,682 L869,666')]
clr=[('869,666 L878,688 L887,692 L893,690','869,666 L877,682 L879,688 L883,691 L887,692 L893,690')]
f=re.search(r'<path id="floor-1"[^>]*>',s)[0]
ed('wall-19',rock); ed('wall-10',cl)
ed('floor-1',(rock if rock[0][0] in f else rev)+(cl if cl[0][0] in f else clr))
open(P,'w').write(s)
