"""Edits scratch/r0-decor.svg (the last run's decor) into out/decor.svg. Variant A or B of the reef's west end."""
import sys
t=open('scratch/r0-decor.svg').read(); v=sys.argv[1]
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
# headland: the coast and the open edge of the sea end farther west
rep('d="M400,989 L384,988 L342,986 L326,996"','d="M342,986 L326,996"')
rep('L342,986 L384,988 L400,989 L402,940 L400,880 L384,832 L336,790 L250,764','L342,986 L322,944 L296,890 L262,842 L214,804 L150,782 L90,768')
V={'A':('M704,1078 L684,1088 L668,1088','M668,1088 L684,1088','640,880 L662,960 L668,1024 L656,1064'),
   'B':('M704,1078 L684,1088 L652,1086 L634,1078','M634,1078 L652,1086 L684,1088','632,950 L628,1016 L616,1050 L600,1068')}[v]
rep('d="M704,1078 L684,1088 L652,1086 L634,1078"','d="%s"'%V[0])
rep('M634,1078 L652,1086 L684,1088',V[1]); rep('632,950 L630,1020',V[2])
def arrow(i,g,x,y,r,k=.4):
    global t
    u=f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x-44*k:g}" y="{y-21*k:g}" width="{112*k:g}" height="{40*k:g}" transform="rotate({r} {x} {y})"/>\n'
    a=f'<g id="{g}"'; n=t.index('</g>',t.index(a)); t=t[:n]+u+t[n:]
arrow('drop.neck-north','reef-path',1058,1180,90)
arrow('drop.neck-west','reef-path',964,1283,180)
open('out/decor.svg','w').write(t)
