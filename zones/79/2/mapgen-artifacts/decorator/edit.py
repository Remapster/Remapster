# r0: takes out the z27c arrow, moves bushes off the signs, adds the portal's name
import re,json
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<path id="exit-arrow-z27c(?:-head)?"[^>]*/>\n','',s); assert n==2
s=re.sub(r'<g id="tunnels" data-name="Tunnels">\s*</g>\n','',s) if False else s
W={1:(88,54),2:(62,41),3:(32,25)}
def bush(i,k,x,y,w,h,mir):
    global s
    t=f' transform="translate({round(2*x+w)} 0) scale(-1 1)"' if mir else ''
    s,n=re.subn(rf'<use id="bush-{i}"[^>]*/>',f'<use id="bush-{i}" data-layer="decorations" href="#rm-bush-{k}" x="{x}" y="{y}" width="{w}" height="{h}"{t}/>',s); assert n==1
bush(6,2,922.5,786,57,37.7,True)
bush(9,3,912.7,934.2,34.6,27,True)
bush(10,2,891,941,57,37.7,False)
bush(11,3,913.2,966.8,33.6,26.2,True)
bush(23,2,802.5,1044.9,58.9,38.9,True)
bush(24,2,795.5,1057.9,58.9,38.9,True)
bush(20,3,1124.7,1052.2,34.6,27,True)
bush(21,3,1171,1045,32,25,False)
bush(22,2,1185,1046,62,41,True)
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='portal.whitegate']+[{
 "anchor":{"map":[1165,1101]},"id":"portal.whitegate",
 "label":{"align":"center","offset":[4,-91],"text":"Aht Urhgan\nWhitegate","valign":"middle"},
 "leader":{"points":[],"shape":"straight","start":"dot","attach":"bottom"},
 "note":"brief: exit to Aht Urhgan Whitegate (50), Runic Portal, at (1188, 1121); the game map prints no name. N-02: small and pale, type door. North of the hollow, as there is no room beside it; the dot stands on the hollow's floor west of the tent",
 "type":"door"}]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
