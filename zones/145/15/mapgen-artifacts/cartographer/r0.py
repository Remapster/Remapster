import re
p='out/drawing.svg'; s=open(p).read()
tok={m[1]:m[0] for m in re.finditer(r'^\.(rm-[\w-]+)\{.*?\}$',open('style/tokens.css').read(),re.M)}
a,b=s.index('<style id="rm-tokens">'),s.index('</style>')
names=re.findall(r'^\.(rm-[\w-]+)\{',s[a:b],re.M)
s=s[:a]+'<style id="rm-tokens">\n'+'\n'.join(tok[n] for n in names if n in tok)+'\n'+s[b:]
def sub(o,n,k):
    global s
    r=' L'.join(reversed(o.split(' L'))); q=' L'.join(reversed(n.split(' L')))
    c=s.count(o)+(s.count(r) if r!=o else 0); assert c==k,(o,c)
    s=s.replace(o,n)
    if r!=o: s=s.replace(r,q)
sub('880,856 L890,858 L900,856','880,855 L890,856 L900,855',2)
sub('1239,921 L1252,927','1246,921 L1253,927',2)
sub('729,999 L734,989 L742,984','728,998 L731,991 L740,984',2)
sub('946,892 L953,876 L958,872','946,892 L953,882 L954,876 L958,872',2)
sub('1004,910 L1008,920','1004,909 L1008,915',2)
open(p,'w').write(s)
