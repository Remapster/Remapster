s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("1166,781 1178,774 1190,774 1199,778 1205,788","1166,781 1178,774')\nln('hill-e','low-ground','1186,774 1190,774 1199,778 1205,788")
r("ln('hill2','low-ground','1160,822 1166,827')\n","")
r("'hill hill2',[]","'hill hill-e',['1178,774 1186,774','1160,822 1166,827']")
open('scratch/build.py','w').write(s)
h=open('out/handoff.json').read()
h=h.replace('"id":"plateau-tongue","for":["decorator","reviewer"],','"id":"plateau-tongue","for":["decorator","reviewer"],"meant":true,')
open('out/handoff.json','w').write(h)
