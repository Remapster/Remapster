import re
from PIL import Image
im=Image.open('views/map-836-1024-1020-1150-x8.png').convert('RGB')
from collections import Counter
for n,b in {'G9':(849,1097,861,1108),'H9n':(995,1098,1008,1107),'H9s':(995,1133,1008,1142),'H8n':(995,1034,1008,1043),'H8s':(995,1070,1008,1079)}.items():
    c=Counter(im.crop([int((b[0]-836)*8),int((b[1]-1024)*8),int((b[2]-836)*8),int((b[3]-1024)*8)]).getdata()); print(n,[('#%02x%02x%02x'%k,v) for k,v in c.most_common(4)])
s=open('map.svg').read()
g=s[s.index('<g id="tone"'):]; g=g[:g.index('</g>')]
for p in re.findall(r'<path[^>]*>',g):
    d=re.search(r' d="([^"]*)"',p).group(1)
    print(re.sub(r' d="[^"]*"','',p))
    for sub in d.split('M')[1:]:
        n=[float(x)*4 for x in re.findall(r'-?[\d.]+',sub)]
        print('   ',min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2]))
