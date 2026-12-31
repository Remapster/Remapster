import json
p='out/handoff.json'
d=json.load(open(p))
for i,e in enumerate(d):
    if e['id']=='names-kept':
        d[i]={"id":"tower-name-out","for":["reviewer"],"applies_to":{"box":[930,670,1122,866]},"text":"Remark heavens-tower-no-name: the name Heavens Tower is taken out (N-15), and nothing stands in its place. The tower's gold shape and outline are unchanged. The group in decor.svg keeps its data-name, as in drawing.svg: it names the area in the file and is not lettered on the map."}
        d.insert(i+1,{"id":"auction-house-name-kept","for":["reviewer"],"text":"North Auction House keeps its name, as remark heavens-tower-no-name asks: it is open floor that people still reach. It is now the only name on the map. The game map of this event prints no names of buildings: the text and its note come from the original, whose game map is not in this folder. Its leader crosses two lines, as in the approved original."})
        break
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
