import json
r=json.load(open('round.json'))
print({k:(v if len(json.dumps(v))<1500 else type(v).__name__+str(len(v))) for k,v in r.items() if k!='handoffs'})
print(json.dumps(r.get('new_remarks'),indent=1)[:14000])
