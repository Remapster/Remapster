import json,re
p='out/decor.svg'; s=open(p).read(); css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+css+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
way={'lift.north':'lift @097, a way to map 9/3','lift.east':'lift @098, a way to map 9/3','lift.south':'lift @09a, a way to map 9/3','lift.west':'lift @099, a way to map 9/3','lift.hall':'lift @092, a way to map 9/0'}
for l in d['labels']:
    l['label']['text']='Elevator'; l['type']='building'
    w='it stands on the paper beside the lift' if l['id']!='lift.hall' else 'no room on the platform, so it stands on the paper north-west of the hall with a leader'
    l['note']=f"brief: {way[l['id']]}; the word Elevator and the upright lettering are those of E-10. The game map prints no name here; {w}"
json.dump(d,open(p,'w'),indent=2)
