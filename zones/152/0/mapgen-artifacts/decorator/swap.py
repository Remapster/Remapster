import re,sys
old=open('scratch/decor.r0.svg').read(); s=open('scratch/good.svg').read()
for i in sys.argv[1:]:
    if i.startswith('-'): s=re.sub(r'<(path|use) id="%s"[^>]*/>\n'%i[1:],'',s); continue
    o=re.search(r'<path id="%s"[^>]*/>'%i,old)[0]; s=re.sub(r'<path id="%s"[^>]*/>'%i,lambda m:o,s)
open('out/decor.svg','w').write(s)
