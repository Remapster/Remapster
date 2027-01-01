import re
s=open('preview/map.svg').read()
i=s.index('<g id="walls.gen.L0"')
for n in ('wall-t4ec45','wall-tfad71','ledge-te43c2'):
    k=s.index('<g id="%s"'%n,i); print(n,s[k:s.index('</g>',k)][:1500],'\n')
for m in re.finditer(r'<(path|rect|line|g|use)[^>]*>',s):
    t=m.group(0)
    if re.search(r'(?<![\d.])(242\.[5-9]|269\.[0-4])\d*[, ]27[12]',t): print(s.count('\n',0,m.start())+1,t[:350])
