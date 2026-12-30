s=open('scratch/try.py').read()
a=s.index('Hs='); b=s.index('for h in Hs')
s=s[:a]+'''Hs={'H3':'L324,960 L306,910 L276,860 L230,815 L160,785','H4':'L300,972 L262,930 L224,880 L180,830 L110,795'}
Gs={'G1':"'640,900 L656,980 L652,1040'"}
src=src.replace("rep('L342,986 L384,988 L400,989","rep('L326,996 L342,986 L384,988 L400,989").replace("'L342,986 L344,940","'L326,996 L342,986 L344,940").replace(HL,"rep('<path id=\\"coast.headland\\" class=\\"rm-s-decoration\\" data-layer=\\"decorations\\" d=\\"M400,989 L384,988 L342,986 L326,996\\"/>\\\\n','')")
H0='L326,996 '+H0
Hs={k:'L326,996 '+v for k,v in Hs.items()}
'''+s[b:]
open('scratch/try2.py','w').write(s)
