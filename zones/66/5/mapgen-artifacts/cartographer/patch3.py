s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("SOUTH = {","""EAST = {  # its east side runs the other way: the ramp lies at (1186, 918)
 'n1': "1187,883 1185,887 1182,906 1183,912 1181,919",
 'n2': "1191,917 1189,928 1183,939 1185,950 1185,968 1187,973",
}
SOUTH = {""")
r("q = P(SOUTH[name]) if south and name in SOUTH else","own = {'south-pool': SOUTH, 'east-pool': EAST}.get(g, {})\n            q = P(own[name]) if name in own else")
open('scratch/build.py','w').write(s)
h=open('out/handoff.json').read()
assert '(1186, 938)' in h
open('out/handoff.json','w').write(h.replace('(1186, 938)','(1186, 918)'))
