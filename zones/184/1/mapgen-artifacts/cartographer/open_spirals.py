p='out/drawing.svg'; s=open(p).read()
for a,b in [('d="M723,832 A19,19 0 1 0 704,851 L704,889"','d="M723,832 A19,19 0 1 0 704,851"'),
            ('d="M723,1216 A19,19 0 1 1 704,1197 L704,1159"','d="M723,1216 A19,19 0 1 1 704,1197"')]:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
