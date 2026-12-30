import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="South Gustaberg reads clearly and is ready for the editors: ways, terraces, pits, coast and exits fit the data and the game map. The three new remarks are carried out: the lighthouse stands on a wide base, Vomp Hill has the region type, and the banner of Bastok stands on empty paper near its gates. No new findings."
d['remarks']={"decorator:lighthouse-broad-base":"followed","decorator:vomp-hill-region-type":"followed","decorator:banner-bastok":"followed"}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
