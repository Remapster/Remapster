import json,subprocess,re,sys,os
P=os.getcwd()
br=[{"source":"main","level":1,"box":[212,253,226,264],"h":[-33.6,-33]},{"source":"main","level":1,"box":[271,240,282,250],"h":[-33.6,-33]}]
for a in (3,3.5,4,4.5,5,5.5,6):
    T={"format":"remapster-trim/2","trims":[
     {"name":"tunnels","why":"x","target":[{"source":"main","level":0}]+br,"exclude":[{"source":"main","level":0,"box":[219.5,252.5,226.5,259.5],"h":[-41.5,-34.5]},{"source":"main","level":0,"box":[275.5,244.5,282.5,251.5],"h":[-41.5,-34.5]}],"ops":[{"op":"cut","above":a,"why":"x"}]},
     {"name":"under-bridges","why":"x","target":[{"source":"main","level":0}],"ops":[{"op":"cut","above":a,"why":"x"}]}]}
    f=f'{P}/scratch/try{a}.json'; json.dump(T,open(f,'w'))
    r=subprocess.run(['./mg','extract','cover','273/2','--trim-file',f,'--no-history'],capture_output=True,text=True)
    o=r.stdout+r.stderr
    print(a); print('\n'.join(l[:230] for l in o.splitlines() if re.match(r'(tunnels|under-bridges) \||all reached|passed|.*rror',l)))
