import re,collections
import xml.etree.ElementTree as E
for i in (1,2,3,4):
  for f in ("drawing","decor"):
    print("==",i,f)
    def w(n,l):
      for c in n:
        t=c.tag.split('}')[-1]
        if t=='g': w(c,l+'/'+(c.get('id') or c.get('class') or ''))
        else:
          a=dict(c.attrib); a.pop('d',None); 
          nums=re.findall(r'-?\d+\.?\d*',c.get('d') or c.get('points') or '')
          k=(l,t,a.get('class'),a.get('data-unreached'),a.get('href') or a.get('{http://www.w3.org/1999/xlink}href'))
          C[k].append((a.get('id'),nums[:2],len(nums)//2,a.get('x'),a.get('y'),a.get('width')))
          w(c,l)
    C=collections.defaultdict(list)
    w(E.parse(f"maps/{i}/{f}.svg").getroot(),'')
    for k,v in C.items(): print(k,len(v),v[:60] if len(v)<70 and ('unreached' or 0) and (k[3] or 'land' in str(v) or 'coast' in str(v) or 'isl' in str(v)) else v[:4])
