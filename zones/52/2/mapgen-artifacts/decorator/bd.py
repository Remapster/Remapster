import re,sys
def g(f):
    s=open(f).read(); r=set()
    for t in re.findall(r'<use[^>]*rm-wood-bush[^>]*>',s):
        a=dict(re.findall(r'([\w:-]+)="([^"]*)"',t)); r.add((a.get('x'),a.get('y'),a.get('width'),a.get('transform'),a.get('href') or a.get('xlink:href')))
    return r
a,b=g('scratch/before.svg'),g('preview/map.svg')
print(len(a),len(b),'gone',sorted(a-b,key=str),'new',sorted(b-a,key=str))
