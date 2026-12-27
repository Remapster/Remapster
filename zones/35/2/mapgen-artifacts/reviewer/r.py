import json
r=json.load(open('round.json')); print(r['new_remarks'],r['why'],r['loop'],r['of']); [print(h['from'],h['id'],h['text']) for h in r['handoffs'] if h['from']=='decorator' or 'column' in h['id']]
