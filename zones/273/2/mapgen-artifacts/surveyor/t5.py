import sys,json,subprocess,os,re
sys.path.insert(0,'scratch'); from make5 import build
P=os.getcwd()
for kw in [{},{'tun':-.5},{'tun':.5},{'cave':2},{'cave':-1.5},{'ch':-28}]:
    f=P+'/scratch/t5.json'; json.dump(build(**kw),open(f,'w'))
    o=subprocess.run(['./mg','extract','cover','273/2','--trim-file',f,'--no-history'],capture_output=True,text=True); o=o.stdout+o.stderr
    print(kw)
    for l in o.splitlines():
        if re.match(r'(tunnels|under-bridges) \||all reached|Traceback|.*unknown',l): print('  ',l[:150])
