import json
t=" svgq labels also names wall-19 and ledge-7, and svgq leaders says that the leader of Carmelide's Jewelry crosses the name: that too is only the box. The letters stay about 11 px from the leader."
for p,i in(('out/handoff.json','gold-street-letters'),('out/replies.json','F008')):
    h=json.load(open(p)); [e.__setitem__('text',e['text']+t) for e in h if e['id']==i]
    json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
