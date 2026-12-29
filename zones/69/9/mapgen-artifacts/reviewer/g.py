import json
p='out/review-delta.json'; d=json.load(open(p)); f=d['new'][1]
f['box']=[764,1180,790,1218]
f['text']=f['text'].replace('(800,1160)','(768,1184)').replace('y 1178','y 1201').replace('y 1190','y 1215').replace('y 1194','y 1218')
json.dump(d,open(p,'w'),indent=1); print(f)
