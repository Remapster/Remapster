import re
p='out/decor.svg';s=open(p).read()
for n in ['exit','corner','gate','north','mid-n','mid-s','mid-e']:
    s,c=re.subn(r'((?:<path id="stair-%s-\d+"[^>]*/>\s*)+)'%n, lambda m:f'<g id="flight-{n}">\n{m[1].rstrip()}\n</g>\n',s)
    assert c==1,(n,c)
open(p,'w').write(s)
