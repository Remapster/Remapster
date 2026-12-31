p='out/report.md'; t=open(p).read()
a='''- J-7: the fade begins at about the exit line, so the last px before the exit look a little paler than at other exits.
'''
assert t.count(a)==1
open(p,'w').write(t.replace(a,'''- J-7: the way past the exit is short, 13 px beyond the exit line. The lower tunnel leaves no room for more.
'''))
