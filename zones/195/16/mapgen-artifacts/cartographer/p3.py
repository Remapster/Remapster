s=open('scratch/h.py').read()
s=s.replace("""e('exits-behind-drops','Exits z5f4 and z5f8 are joined to the rest only by drops that work one way (one-way-drop-2, -4 and -5), so reach calls them shut. That is so in the heights.',[948,1040,1322,1130],meant=True),""",
"""e('exit-z5f8-behind-drops','Exit z5f8 is joined to the rest only by drops that work one way (ledge-4 and ledge-5), so reach calls it shut. That is so in the heights.',[1300,1040,1324,1130],meant=True),
e('exit-z5f4-behind-drop','Exit z5f4 is joined to the rest only by a drop that works one way (ledge-2), so reach calls it shut. That is so in the heights.',[940,918,964,938],meant=True),""")
open('scratch/h.py','w').write(s)
