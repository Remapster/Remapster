import json
p='out/labels.json'; d=json.load(open(p))
gone={'teleport.maw_abyssea_right:215','dynamis-buburimu'}
d['labels']=[l for l in d['labels'] if l['id'] not in gone]
json.dump(d,open(p,'w'),indent=2); open(p,'a').write('\n')
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-kept':
        e['text']="decor.svg is the original's as it is now, unchanged. None of the nine places in the table of differences needs other water, landmarks or decorations: places 1 to 4 are changes of floor and rock, which are the drawing's; places 5 to 9 are gone exits. labels.json differs from the original's by two labels, see two-names-out. No decor and no label lies behind the closings at D-7, F-6, I-9 and K-6."
    if e['id']=='i9-closed-at-fence':
        e['text']=e['text'].replace("Nothing of mine lay behind it, so nothing was taken out.","The label dynamis-buburimu, which came over from the original and stood behind the closing, is taken out (F004).")
h.insert(1,{"id":"two-names-out","for":["reviewer"],"text":"F004, F005: the original names its way into Dynamis at I-9 (dynamis-buburimu) and its maw at F-7 (teleport.maw_abyssea_right:215). Neither way is here, so both labels and their leaders are out of labels.json, with nothing in their place. This difference from the original is meant; if the original's labels are copied over again, both have to come out again."})
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
