import json,subprocess,re,glob
c=json.load(open(sorted(glob.glob('scratch/cover-history/*/cover.json'))[-1]))
print('passed',c['passed'],[(l['layer'],l['visible_share']) for l in c['layers']])
L=c['left_out'];ps=L['patches']+L['unreached'];print(len(ps),L['more'],L['other'])
for p in ps:
    x,y=[v/4 for v in p['px']]
    o=subprocess.run(['./mg','extract','meshes','132/0','--trim','plateau','--at',str(x),str(y)],capture_output=True,text=True).stdout
    m=re.findall(r'^(0:\d+) \| (\S+) \|.*\| (-?[\d.]+ to -?[\d.]+)\s*$',o,re.M)
    print(p['px'],p['area_u2'],p['h'],[(a,b,h) for a,b,h in m if not b.startswith(('_rat','_kusa'))])
