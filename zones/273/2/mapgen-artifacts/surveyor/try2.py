import json,subprocess,re,os,copy
P=os.getcwd(); base=json.load(open('scratch/trim-r3.json'))
def run(T,name):
    f=f'{P}/scratch/tt.json'; json.dump(T,open(f,'w'))
    r=subprocess.run(['./mg','extract','cover','273/2','--trim-file',f,'--no-history'],capture_output=True,text=True)
    print('##',name)
    for l in (r.stdout+r.stderr).splitlines():
        if re.match(r'(tunnels|under-bridges|x) \|',l): print('  ',l)
        if 'all reached' in l: print('  ',l[:140])
for L in (0,1,2):
    T=copy.deepcopy(base); T['trims']=T['trims'][:1]; T['trims'][0]['target']=[{"source":"main","level":L}]; run(T,f'level {L}, r3 cuts')
for b in [(-51.5,-47.5),(-47.5,-41.1),(-41.1,-37),(-37,-31),(-31,-27),(-27,-15)]:
    T=copy.deepcopy(base); T['trims']=T['trims'][:1]; T['trims'][0]['target']=[{"source":"main","level":0,"h":list(b)}]; run(T,f'level 0 h {b}')
for d in (-1,-.5,.5,1,1.5,2,3):
    T=copy.deepcopy(base)
    for t in T['trims']:
        for o in t['ops'][:11]: o['h']+=d
    run(T,f'main cuts raised {d}')
