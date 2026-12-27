s=open('scratch/stairs.py').read()
a=s.index('N=8'); b=s.index('def pd')
s=s[:a]+'''import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 17
Y=1218
S=fan([(1044,Y),(1044,1248),(1052,1258),(1086,1258)],[(1004,Y),(1004,1270),(1030,1301),(1086,1301)],N)
S+=fan([(1090,1258),(1124,1258),(1132,1248),(1132,Y)],[(1090,1301),(1143,1301),(1172,1275),(1172,Y)],N)
'''+s[b:]
open('scratch/stairs.py','w').write(s)
