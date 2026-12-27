p='scratch/build.py'; s=open(p).read()
a="s=open('decor.svg').read()\n"; assert s.count(a)==1
s=s.replace(a,a+"s=re.sub(r'(<g id=\"[^\"]+\" data-name=\"[^\"]*\">\\n).*?(</g>)',r'\\1\\2',s,flags=re.S)\n")
open(p,'w').write(s)
