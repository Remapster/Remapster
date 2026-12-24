import re,sys
from lxml import etree
from shapely.geometry import LineString,box
def traced():
  o={}
  for p in etree.parse('walls.svg').iter('{http://www.w3.org/2000/svg}path'):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',p.get('d'))]
    if len(n)<4: continue
    o[p.get('id')]=(dict(p.attrib),list(zip(n[::2],n[1::2])))
  return o
if __name__=='__main__':
  b=box(*map(float,sys.argv[1:5]))
  for i,(a,pts) in traced().items():
    l=LineString(pts)
    if b.contains(l) or (len(sys.argv)>5 and b.intersects(l)):
      print(i,a.get('data-kind','-'),a['data-trace'],a.get('data-h'),'L%d'%l.length,a['d'].count('M'),' '.join('%d,%d'%p for p in pts))
