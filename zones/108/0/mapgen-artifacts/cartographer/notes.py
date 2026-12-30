import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='crag-of-dem':
        e['text']=e['text'].replace('The Crag of Dem has no wall lines on purpose','The Crag of Dem has no wall lines on purpose, except the one along its eastern ridge (see crystal-ridge-east)')
    if e['id']=='crystal-ridge':
        e['text']="The pale crystal ridge has one natural wall on its middle line, wall-921: 1502,660; 1487,687; 1468,708; 1447,749, as the remark crystal-chain-walls asks. The chain of crystals should hide it. Its north end runs about 8 px past the cliff line wall-te58fc, onto the paper, because the ridge goes on into the cliff there: the chain must cover that end too. Its south end is open on purpose."
        e['applies_to']['box']=[1440,652,1512,756]
h.append({"applies_to":{"box":[1248,870,1330,892]},"for":["decorator","reviewer"],"id":"crystal-ridge-east","text":"The ridge east of the Crag of Dem has one natural wall, wall-922: 1280,882 to 1324,880, as the remark crystal-chain-walls asks. It is open at both ends in the drawing. In the data the ridge also blocks the way from 1280 west to the crag at about 1252, so the landmark or the chain must close that stretch. At 1280 the ridge's middle is nearer y 880."})
h.append({"applies_to":{"box":[700,1160,890,1330]},"for":["decorator","reviewer"],"id":"tone-highest","text":"The highest point of the height tone is set to 110 yalm, as the remark tone-highest-southwest asks. The high ground is less light on the whole map, the southern gorges too. The road is not in my preview: please check that it shows to its end at 782,1305."})
json.dump(h,open(p,'w'),indent=1)
