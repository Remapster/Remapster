import hashlib,re
def h(b): return hashlib.sha1(b).hexdigest(), hashlib.sha1(b"blob %d\0"%len(b)+b).hexdigest()
s=open('drawing.svg',newline='').read()
print('now',h(s.encode()))
print('decor',h(open('decor.svg','rb').read()))
t=re.sub(r'<path id="wall-4"[^\n]*\n','',s)
t=t.replace(' M1028,1024 L1034,1026 L1036,1029 L1035,1032 L1030,1037 L1025,1035 L1023,1030 Z"/>\n<path id="wall-tac','"/>\n<path id="wall-tac')
print('without rock',h(t.encode()))
print('without rock, no fill-rule',h(t.replace(' fill-rule="evenodd"','').encode()))
