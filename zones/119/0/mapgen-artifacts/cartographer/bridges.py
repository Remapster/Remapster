B=[("W 680,748 681,752 680,757","E 690,745 688,749 690,753"),
("W 841,683 842,687 842,691","E 850,686 848,690 850,694"),
("W 1194,941 1193,945 1194,950","E 1202,938 1200,941 1202,945"),
("W 648,1259 649,1263 648,1268","E 656,1262 656,1266 656,1270")]
n=52; out=[]
def line(layer,pts):
    global n
    out.append(f'<path id="ledge-{n}" class="rm-s-wall" data-layer="{layer}" d="M{" L".join(pts)}"/>'); n+=1
for w,e in B:
    w=w.split()[1:]; e=e.split()[1:]
    line("walls",w); line("walls",e)
    line("walls-hidden",[w[0],e[0]]); line("walls-hidden",[w[-1],e[-1]])
s=open("drawing.svg").read()
i=s.index('</g>',s.index('id="road-banks"'))
open("out/drawing.svg","w").write(s[:i]+"\n".join(out)+"\n"+s[i:])
