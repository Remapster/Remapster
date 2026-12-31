import re,json
p='out/decor.svg'; s=open(p).read()
d="M706,705 L711,718 L715,707 L720,719 L728,695 L736,719 L741,707 L745,718 L750,705 L753,716 L757,727 L756,735 L754,742 L759,750 L763,760 L767,774 L773,786 L774,798 L771,809 L757,808 L749,800 L730,803 L711,800 L702,797 L690,797 L688,788 L691,780 L699,769 L702,757 L702,749 L705,742 L700,735 L699,727 L703,716 Z"
s,n=re.subn(r'(<path id="delkfutts-tower" [^>]* d=")[^"]*',lambda m:m[1]+d,s); assert n==1
s=s.replace('M712,720 L712,731 L706,741 M744,720 L745,731 L752,741','M711,721 L712,731 L707,741 M745,721 L745,731 L752,741')
open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p))
for l in j['labels']:
    if l['id']=='place.delkfutts-tower':
        l['anchor']['map']=[723,737]; l['label']['offset']=[-61,-204]; l['leader']['points']=[[-21,-157]]
        l['note']="gamemap: printed at (576, 642); the cave this map adds lies there, so it stands north of the cave with a leader that ends in the upper body of the tower (tower-front-view)"
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='tower-from-above':
        e['id']='tower-shorter'; e['applies_to']={'box':[688,692,774,809]}
        e['text']="Delkfutt's Tower is drawn from the front by the remark tower-front-view: shorter than on the game map, so that it hides nothing of the north-west cave. It covers the end of the way in and the ends of ledge-5 and ledge-6 on purpose. In F007 these two ledges ended on the old circle; the tower that stood there is gone and its outline now lies over both ends."
    if e['id']=='conduits-over-walls':
        e['id']='chains-over-walls'; e['applies_to']={'box':[560,716,1254,1378]}
        e['text']="The crystal ridges are chains by the remark crystal-ridges-as-chains, along its points. They lie over cave walls, the coast and the sea on purpose. The one in E-6 is not on the game map but is in the data. The one in J-8 lies over the east mouth of the covered way there; people pass under or beside it."
    if e['id']=='tower-labels': e['text']=e['text'].replace("its leader crosses both sides of the narrow cave corridor","its leader crosses both dashed sides of the cave and goes in between two spires")
h.append({"id":"jeuno-banner","for":["reviewer"],"applies_to":{"box":[1232,1091,1672,1477]},"text":"The banner of Jeuno (N-16) stands on the open sea at full size, at the first place svgq.py banner gives. The rule allows the sea for Jeuno. The map had no small label The Grand Duchy of Jeuno to take out."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
