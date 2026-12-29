import re,sys,xml.etree.ElementTree as E
t=E.parse(sys.argv[1] if len(sys.argv)>1 else 'out/drawing.svg')
for g in t.getroot():
  if 'id' not in g.attrib: continue
  print('##',g.get('id'))
  for p in g:
    d=p.get('d') or str(dict(p.attrib)); n=[int(float(x)) for x in re.findall(r'-?\d+\.?\d*',d)] or [0,0]
    x,y=n[::2],n[1::2]
    ex={k:v for k,v in p.attrib.items() if k not in('id','d','class','data-layer','fill-rule')}
    print(p.get('id'),p.get('data-layer'),p.get('class')[5:],(min(x),min(y),max(x),max(y)),ex,d if len(d)<150 else d[:60]+'...'+d[-40:]+f' [{len(d)}]')
