import subprocess,math,json,sys
H={}
for a in range(844,956,40):
  for b in range(840,946,40):
    o=json.loads(subprocess.run(['./mgpy','measure.py','grid',str(a),str(b),str(a+39),str(b+39),'--step','1','--trim','main','--json'],capture_output=True,text=True).stdout)
    if a==844 and b==840: print(str(o)[:300])
    H[a,b]=o
json.dump({f'{k[0]},{k[1]}':v for k,v in H.items()},open('scratch/h.json','w'))
