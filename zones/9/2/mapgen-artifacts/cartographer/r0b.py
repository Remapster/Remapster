import re
p='out/drawing.svg'; s=open(p).read()
def end(i,old,new):
    global s
    pat=r'(<path id="%s"[^>]* d="[^"]*)L%s"'%(i,old); s,n=re.subn(pat,lambda m:m[1]+'L%s"'%new,s); assert n==1,i
# end the balcony walls inside the ring's line, so that no cap pokes out
end('wall-t112c0','983,983','982,983'); end('wall-t135cc','983,983','983,982')
end('wall-t42ce6','983,1065','982,1065'); end('wall-t69f3c','983,1065','983,1066')
end('wall-t1cf99','1065,983','1066,983'); end('wall-t6e00f','1065,983','1065,982')
end('wall-taa36b','1065,1065','1066,1065'); end('wall-t233a9','1065,1065','1065,1066')
open(p,'w').write(s)
