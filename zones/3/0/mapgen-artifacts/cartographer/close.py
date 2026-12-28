import json
p='out/drawing.svg'; s=open(p).read()
W='M492,896 L696,896 L696,768 L719,708 L758,650 L806,598 L856,559 L913,523 L958,504 L1005,491 L1043,491 M492,1050 '
W2='M1043,491 L1005,491 L958,504 L913,523 L856,559 L806,598 L758,650 L719,708 L696,768 L696,896 L492,896 L492,1050 '
E='M1556,896 L1352,896 L1352,768 L1329,708 L1290,650 L1242,598 L1192,559 L1135,523 L1090,504 L1043,491 M1556,1050 '
E2='M1043,491 L1090,504 L1135,523 L1192,559 L1242,598 L1290,650 L1329,708 L1352,768 L1352,896 L1556,896 L1556,1050 '
for a,b in ((W,W2),(E,E2)):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
e=next(x for x in h if x['id']=='no-exits')
e['text']=("The map has no exit in the data, so svgq reach calls the whole deck an island. The boarding platforms at the two sides "
 "(y 896 to 1050 px) are closed at their outer ends, x 492 and x 1556 px, with the same line as the rest of the deck. "
 "The editors asked for it (platforms-closed), as an exception to E-01 for ships.")
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
