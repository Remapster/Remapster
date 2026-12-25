s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("840,1302 850,1298','850,1290 855,1297',","840,1302 848,1299 850,1290',")
r("915,811 943,811","915,811 941,811"); r("922,821 939,821","922,821 941,821")
r("979,1076 1035,1076","979,1076 1040,1076"); r("1018,1067 1042,1067","1018,1067 1040,1067")
r("""    G.append((name,name""","""    under=name in('north-tunnel','middle-tunnel','cloister-tunnel','south-tunnel')
    if under: a,b=a+c[1:],b+e[1:]   # past the exit it lies under the desert's own floor: compose draws no sides there
    G.append((name,name""")
r("""'data-covered="yes" ')]))""","""'data-covered="yes" ')][:3 if under else 4]))""")
open('scratch/build.py','w').write(s)
