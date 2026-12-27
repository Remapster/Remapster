import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['applies_to'].pop('meant',None): e['meant']=True
    e['text']=e['text'].replace("Three things to know of the raised round dais in four of the round halls: it","The raised round dais in four of the round halls").replace("dais in four of the round halls stands","dais in four of the round halls stands").replace("is the one in H-7; the others","is the one at (1090, 896); the others")
json.dump(h,open('out/handoff.json','w'),indent=1)
print(h[4])
