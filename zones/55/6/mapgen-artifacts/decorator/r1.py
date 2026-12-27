import re
b=open('scratch/build.py').read()
b=b[:b.index("def st(")]
exec(b)
s=open('out/decor.svg').read()
d=re.search(r' d="([^"]*)"',water)[1]
s,n=re.subn(r'(<path id="water\.sea"[^>]*? d=")[^"]*',lambda m:m[1]+d,s)
s,k=re.subn(r'(<path id="coast-south"[^>]*? d=")[^"]*',r'\1M826 1184 L824 1190 L812 1200 L796 1210',s)
print(n,k); open('out/decor.svg','w').write(s)
