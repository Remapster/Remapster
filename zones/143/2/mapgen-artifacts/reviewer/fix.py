p='out/review-delta.json';s=open(p).read()
a="lies across the whole width from y 773 to 779"
assert a in s
s=s.replace(a,"lies between y 773 and 779, across the whole width at y 776 to 777")
open(p,'w').write(s)
import json;d=json.loads(s);print(d['new'][0]['text']);print(len(d['new']),len(d['coverage']))
