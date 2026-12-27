import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# pits: the lip of the opening, 20 px; the low rim round it is floor
for x,y,idn in((992,928,'wall-t29740'),(1120,992,'wall-t764f9'),(1056,1120,'wall-t696c8')):
    m=re.search(r'<path id="%s"[^>]*/>'%idn,s); old=m[0]
    a,b,c,d=x-10,y-10,x+10,y+10
    new=re.sub(r' d="[^"]*"',f' data-hole="1" d="M{a},{b} L{c},{b} L{c},{d} L{a},{d} Z"',old)
    sub(old,new)
sub(' M1005,941 L1005,915 L979,915 L979,941 Z',' M1002,938 L1002,918 L982,918 L982,938 Z')
sub(' M1133,1005 L1133,979 L1107,979 L1107,1005 Z',' M1130,1002 L1130,982 L1110,982 L1110,1002 Z')
sub(' M1069,1133 L1069,1107 L1043,1107 L1043,1133 Z',' M1066,1130 L1066,1110 L1046,1110 L1046,1130 Z')
# hall: the shaft as one closed line; the outer walls stop where they meet it
sub('L1066,1064 Q1054,1051 1064,1042 A44','L1066,1064 Q1051,1051 1064,1042 A44')
sub('d="M1094,1069 L1082,1069 L1066,1064 A58,58 0 0,1 1009,1080 L1005,1084 L1005,1094"','d="M1094,1069 L1082,1069 L1066,1064"')
sub('d="M954,1043 L965,1043 L968,1038 A58,58 0 0,1 968,1010 L966,1005 L954,1005"','d="M954,1043 L965,1043 L968,1038"')
o=re.search(r'<path id="wall-41"[^>]*/>\n<path id="wall-42"[^>]*/>',s)[0]
w='class="rm-s-wall_built" data-layer="walls"'
sub(o,f'''<path id="wall-41" {w} data-hole="1" d="M968,1010 L977,1010 Q988,1009 991,995 A44,44 0 0,1 1064,1042 Q1051,1051 1066,1064 A58,58 0 0,1 1009,1080 L1011,1072 Q1011,1059 998,1058 L990,1050 Q988,1037 977,1037 L968,1038 A58,58 0 0,1 968,1010 Z"/>
<path id="wall-42" {w} d="M968,1010 L966,1005 L954,1005"/>
<path id="wall-76" {w} d="M1009,1080 L1005,1084 L1005,1094"/>''')
# exit: the way past it as far as the game map draws it
sub('L781,1293 L755,1293 Z','L781,1270 L755,1270 Z')
# the style block: today's tokens for the classes in it
tok=dict(re.findall(r'^\.([\w-]+)(\{.*\})$',open('style/tokens.css').read(),re.M))
s=re.sub(r'^\.([\w-]+)\{.*\}$',lambda m:'.'+m[1]+tok[m[1]],s,flags=re.M)
open(p,'w').write(s)
