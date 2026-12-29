s=open('scratch/build.py').read()
a="for q in(x72,x74,x70)]"
assert a in s
s=s.replace(a,a+"+[LineString([(918,1300),(911,1306),(906,1324)]).buffer(4.5,cap_style=2)]",1)
open('scratch/build.py','w').write(s)
p='out/report.md';t=open(p).read()
t=t.replace("- The game map may lie off the data, so the plains were compared with it by shape only.\n","- The way past exit z070: the pictures show it for about 20 px only. I drew it on to about (906,1324), where the brief says the data goes on.\n")
open(p,'w').write(t)
