s=open('scratch/mk.py').read()
a=s.index('buried=['); b=s.index('ops=[')
new='''R="iwa07, the tall rock at J-9"
buried=[("0:3784",[334.4,273.9,339.3,279.0],[3.3,5.7],R),
("0:3784",[334.3,275.5,339.5,277.5],[0,3.4],R+", its foot"),
("0:3780",[336.0,271.7,339.9,272.9],[0,2.5],"iwa03, the saddle north of the tall rock, its south edge"),
("0:3780",[336.6,266.8,340.6,270.6],[0,2.3],"iwa03, the same saddle, its north edge"),
("0:1846",[256.5,281.7,260.8,284.2],[0,3.5],"join00, the mound up to the south wreck"),
("0:1846",[256.5,284.2,262.3,286.7],[0,3.5],"join00, the same mound"),
("0:3798",[256.8,224.6,264.0,228.3],[0,3.6],"join00, the mound up to the north wreck"),
("0:3779",[261.2,236.6,269.1,238.5],[0,2.3],"iwa03, the saddle at I-8"),
("0:1585",[171.2,256.9,175.5,260.2],[0,4.5],"iwa09, the pillar at E-8"),
("0:1243",[171.0,255.2,172.9,256.3],[0,2.3],"iwa03, the saddle at the foot of that pillar"),
("0:3773",[209.2,235.6,213.0,238.9],[0,2.4],"iwa03, the saddle at G-8")]
'''
s=s[:a]+new+s[b:]
open('scratch/mk.py','w').write(s)
