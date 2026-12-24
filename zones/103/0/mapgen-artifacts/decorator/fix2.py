s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("(574,864)","(562,866)")
r("(556,838),(528,854)","(552,834),(524,852)")
r("(804,902),(784,926)","(804,909),(784,934)")
r("ex('z2v4',[10,16],8,30,at=[863,1172]","ex('z2v4',[8,16],10,28,at=[874,1172]")
r("s=subprocess.run(['git','show','HEAD:./out/decor.svg'],capture_output=True,text=True).stdout or open('decor.svg').read()","s=open('scratch/empty.svg').read()")
# exits: start from out/labels.json as it is
open('scratch/build.py','w').write(s)
