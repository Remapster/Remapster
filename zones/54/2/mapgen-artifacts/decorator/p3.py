s=open('scratch/try.py').read()
a=s.index('Hs='); b=s.index('for h in Hs')
s=s[:a]+'''Hs={'H1':'L342,986 L322,944 L296,890 L262,842 L214,804 L150,782'}
Gs={'G3':"'640,880 L664,960 L672,1040'",'G4':"'640,880 L664,960 L672,1040'"}
base=src
'''+s[b:].replace("    open('scratch/try_r0.py'","""    src=base
    if g=='G3': src=src.replace("('M704,1078 L684,1088 L652,1086','M652,1086 L684,1088'","('M704,1078 L684,1088','M684,1088'")
    else:
        src=src.replace("('M704,1078 L684,1088 L652,1086','M652,1086 L684,1088'","('M704,1078 L684,1088 L668,1088','M668,1088 L684,1088'")
    open('scratch/try_r0.py'""",1)
open('scratch/try3.py','w').write(s)
