import re,json
p='out/decor.svg'; s=open(p).read()
a=s.index('<path id="crag.body"'); b=s.index('</g>',a)
new='''<use id="crag" data-layer="landmarks" href="#rm-crag" x="1287" y="976" width="146" height="139"/>
<polyline id="crystal-chain-k8" data-layer="decorations" class="rm-s-detail" data-chain="crystal-chain" points="1440,1040 1483,1040"/>
<polyline id="crystal-chain-l8" data-layer="decorations" class="rm-s-detail" data-chain="crystal-chain" points="1519,1053 1572,1096"/>
'''
s=s[:a]+new+s[b:]
assert 'id="tree-66" data-layer="decorations" href="#rm-conifer" x="791.3"' in s
s=s.replace('href="#rm-conifer" x="791.3"','href="#rm-conifer" x="811.3"')
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
L={l['id'].split(':')[-1]:l for l in d['labels']}
l=L['z2u2']; l['label']['offset']=[141,-113]; l['note']+='; 47 px higher, so that no grid line runs between its lines (N-05)'
l=L['z2u6']; l['type']='exit'; l['style']='label.exit'
l['label'].update(offset=[56,361],wrap=180); l['leader']['points']=[[48,301]]
l['note']="exits.json: the exit label compose generates (rid:z2u6>z5d1); feedback: ordelles-caves-f8-exit-type: full size, moved out to the empty land at F-10 with a leader"
l=L['z2u8']; l['label']['offset']=[-14,-213]; l['leader']['points']=[[-20,-159]]
l['note']+='; 47 px higher, so that name and map number stand between two grid lines (#92)'
l=L['z2ua']; l['type']='place'; l.pop('arrow'); l['label']['offset']=[-46,-27]
l['note']="exits.json: the exit label compose generates (rid:z2ua>z5d5)"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
