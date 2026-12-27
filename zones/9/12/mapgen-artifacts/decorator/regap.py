import re
p='out/decor.svg';s=open(p).read()
def put(i,xs):
    global s
    d=' '.join(f'M{x},980 L{x},1004' for x in xs)
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s);assert n==1
put('stairs-west-upper',range(904,953,6)); put('stairs-west-lower',range(837,886,6))
put('stairs-east-upper',range(1096,1145,6)); put('stairs-east-lower',range(1163,1212,6))
open(p,'w').write(s)
