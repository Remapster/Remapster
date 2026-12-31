import re,json
p='out/decor.svg'; s=open(p).read()
def rm(i):
    global s
    s,n=re.subn(r'<(path|circle) id="%s"[^>]*/>\n'%re.escape(i),'',s); assert n==1,i
def chain(old,new,pts):
    global s
    t='<polyline id="%s" data-layer="decorations" data-chain="crystal-chain" class="rm-s-detail" points="%s"/>\n'%(new,pts)
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%old,t,s); assert n==1,old
chain('conduit-west-cave','chain-west-cave','577,732 594,735 612,742 640,752')
chain('conduit-field','chain-field','853,815 872,826 922,840 940,850')
chain('conduit-east','chain-east','1093,959 1143,1000')
chain('conduit-corner','chain-corner','1224,1028 1238,1056')
chain('conduit-coast','chain-coast','1131,1106 1130,1150 1126,1197')
chain('conduit-cave-north','chain-cave-north','1215,1143 1200,1158 1179,1178 1173,1205 1155,1236')
chain('conduit-cave-south','chain-cave-south','1149,1292 1153,1325 1156,1362')
for i in ('conduit-coast-band-1','conduit-coast-band-2','delkfutts-tower-ring','delkfutts-tower-core',*('delkfutts-tower-spire-'+d for d in 'nesw')): rm(i)
body='''<path id="delkfutts-tower" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M706,703 L710,717 L712,718 L715,707 L719,718 L722,718 L728,695 L734,718 L737,718 L741,707 L744,718 L746,717 L750,703 L753,716 L757,727 L756,735 L753,742 L757,750 L760,762 L766,775 L773,786 L774,798 L771,809 L757,808 L749,800 L730,803 L711,800 L702,797 L690,797 L688,788 L691,780 L699,769 L702,757 L702,749 L705,742 L700,735 L699,727 L703,716 Z"/>
<path id="delkfutts-tower-shoulders" data-layer="landmarks" class="rm-s-detail" d="M712,720 L712,731 L706,741 M744,720 L745,731 L752,741"/>
<path id="delkfutts-tower-arches" data-layer="landmarks" class="rm-s-detail" d="M714,762 Q714,755 720,753 M735,753 Q742,755 741,762"/>
<path id="delkfutts-tower-foot" data-layer="landmarks" class="rm-s-detail" d="M702,796 L704,788 M749,799 L751,789 M718,793 L721,787 L724,793 M732,793 L735,787 L738,793"/>
'''
s,n=re.subn(r'<circle id="delkfutts-tower"[^>]*/>\n',body,s); assert n==1
s=re.sub(r'(<g id="coast"[^>]*>\n)',r'\1<use id="banner" data-layer="decorations" href="#rm-banner-jeuno" x="1232" y="1091" width="440" height="386"/>'+'\n',s)
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id']=='place.delkfutts-tower':
        l['anchor']['map']=[725,736]; l['label']['offset']=[-63,-203]; l['leader']['points']=[[-23,-151]]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
