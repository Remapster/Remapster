p='scratch/build.py'
s=open(p).read()
i=s.index("lab('place.court'"); j=s.index('\n',i)
s=s[:i]+"lab('place.court','place',(772,1048),\"Huntsman's Court\",(-272,-136),'right',[[-136,-136]],note=gm(838,1075,'; moved west with a leader, clear of the circle in the court'))"+s[j:]
s=s.replace("# stairs\n","add('huntsmans-court','<circle id=\"court.circle\" data-layer=\"decorations\" class=\"rm-s-decoration\" cx=\"832\" cy=\"1058\" r=\"39\"/>')\n# stairs\n",1)
open(p,'w').write(s)
