import re
s=open('out/decor.svg').read()
# rock 1 stays the western one, rock 2 the eastern one
a=re.search(r'<use id="rock-northwest-1"[^>]*>',s)[0];b=re.search(r'<use id="rock-northwest-2"[^>]*>',s)[0]
s=s.replace(a+'\n'+b, b.replace('west-2','west-1')+'\n'+a.replace('west-1','west-2'))
s=s.replace('id="pass-west-4" data-layer="decorations" href="#rm-hill" x="870.0"','id="pass-west-4" data-layer="decorations" href="#rm-hill" x="868.5"')
s=s.replace('translate(2004 0)','translate(2006 0)')
open('out/decor.svg','w').write(s)
