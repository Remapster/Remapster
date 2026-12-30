p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
def after(s,i,new):
    k=s.index('id="%s"'%i); e=s.index('/>',k)+2
    nl=s[e:s.index('<',e)]
    return s[:e]+nl+new+s[e:]
L='<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'
assert 'ledge-21"' not in s and 'ledge-22"' not in s
s=after(s,'ledge-10',L%('ledge-21','M1281,692 L1286,699 L1285,708 L1285,714'))
s=after(s,'ledge-13',L%('ledge-22','M1207,1098 L1211,1094 L1217,1091 L1222,1092 L1228,1091'))
open(p,'w',encoding='utf-8',newline='').write(s)
