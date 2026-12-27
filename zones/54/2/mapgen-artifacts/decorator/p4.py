t=open('scratch/build.py').read()
o="for k,v in out.items():\n"
assert t.count(o)==1
t=t.replace(o,"t=re.sub(r'(<g id=\"[^\"]*\"[^>]*>\\n).*?(</g>)',r'\\1\\2',t,flags=re.S)\n"+o)
open('scratch/build.py','w').write(t)
