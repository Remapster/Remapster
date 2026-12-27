import json,re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<circle id="lift-090"[^>]*/>\n','',s)
def fl(i,a,b): return '<path id="%s" data-layer="stairs" class="rm-s-stair" d="%s"/>\n'%(i,' '.join(f'M{x},884 L{x},908' for x in range(a,b+1,5)))
new=fl('stairs-passage-1',1229,1329)+fl('stairs-passage-2',1347,1392)
k='data-name="Passage to Beaucedine Glacier">\n'; assert k in s
s=s.replace(k,k+new); open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
l=[x for x in d['labels'] if x['id']=='door.lift-090'][0]
l['label']['text']='Elevator'
l['note']='brief: lift @090 to map 9/0, named "Elevator" by E-10 (F003 had "Lift"); the game map prints no name. It does not fit in the hall, so it stands outside with a leader.'
json.dump(d,open(p,'w'),indent=1)
