import json,subprocess,re
B={'p60':[258.9,155.8,266.2,165.8,0.3,12.9],'p104':[263.5,297.9,273.6,307.6,0.1,7.4],'p29':[236,179.5,243.7,188.4,0.1,6.0],
'p10':[295.8,224,302.2,229.5,0.3,5.7],'p11':[203.9,184.1,211.6,190.8,0,7.3],'p25':[256.3,202,261.2,206.7,.1,3.5],'p20':[250.2,187.7,254.5,191.3,.1,2.0],
'p140':[312.9,239.7,317.2,246,.3,5.4],'p39':[243.2,303.9,247.7,306.2,5.5,10.1],'p42':[294,221.8,298.2,225.8,0,4],'p53':[310.5,277.2,314.1,279.2,.3,3.4],
'p103':[187,163,189.3,165.4,9.5,9.9],'p106':[265.1,202,267.8,204,1.7,2.4]}
# tighter alternatives: the level 1 pieces' own boxes
base=json.load(open('out/trim.json'))
def run(ops):
    t=json.loads(json.dumps(base));t['trims'][0]['ops']+=ops;json.dump(t,open('scratch/t.json','w'))
    o=subprocess.run(['./mg','extract','cover','55/2','--trim-file','scratch/t.json','--no-history'],capture_output=True,text=True,stdin=subprocess.DEVNULL);m=re.search(r'caves \| ([\d.]+) \| [\d.]+ \| ([\d.]+) \| ([\d.]+)',o.stdout)
    if not m: print(o.stdout[-400:],o.stderr[-400:]);return 0,0
    a,v,h=map(float,m.groups());return a,a*h
a0,h0=run([]);print('base',a0,h0)
for k,b in B.items():
    a,h=run([{"op":"notfloor","box":b[:4],"h":b[4:],"why":"t"}])
    print(k,'target -%.1f hidden -%.1f visible lost %.1f'%(a0-a,h0-h,(a0-a)-(h0-h)))
