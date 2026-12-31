import subprocess
def p(a,b,c,d,n):
    o=subprocess.run(['./mgpy','measure.py','profile',*map(str,(a,b,c,d)),'--n',str(n),'--trim','L0'],capture_output=True,text=True).stdout
    return ' '.join('-' if t[3]=='-' else '%.1f'%float(t[3]) for t in (l.split() for l in o.splitlines()[2:]) if len(t)==4)
for x in(1079,1079.5,1080,1080.5,1081,1081.5,1082,1083): print('5W',x,p(x,940,x,952,36))
for x in(945,946,947,948,949,950,951,952,954,958,962): print('2W',x,p(x,910,x,926,48))
for y in(884,886,888,890,892,894): print('2E',y,p(1006,y,1022,y,48))
for x in(1074,1075,1076,1077,1078): print('6W',x,p(x,968,x,980,36))
