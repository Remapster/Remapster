s=open('scratch/build.py').read()
def R(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)
R("F=F.buffer(2.5).buffer(-4.5).buffer(2)\n","""F=unary_union([F]+[W.buffer(9).buffer(-9).intersection(b) for b in(box(810,1094,1050,1226),box(1286,806,1388,918))])
F=F.buffer(2.5).buffer(-4.5).buffer(2)
WESTX=box(464,820,522.5,890);MHX=box(1150,1142,1200,1182)
ctx=[big(F.intersection(b)) for b in(WESTX,MHX)]
F=F.difference(box(440,820,522.5,890)).difference(box(1145,1142,1205,1230))
""")
R("openings=[box(440,840,524-0,880) if False else box(440,845,449.5,875),box(1140,1206,1175,1225),box(752,722,768,733)]","openings=[box(515,815,523.4,850),box(1140,1141,1200,1150)]")
R("+openings[:2]","+openings+MOUTHS")
R("# traced\n","exec(open('scratch/mouths.py').read())\n# traced\n")
R("""box(1100,1390,1290,1450)])
out=""","""box(1100,1390,1290,1450),box(1098,1280,1140,1335),box(1225,1280,1266,1332)])
cut2=unary_union([box(440,440,1700,527),box(1120,1390,1286,1450)])
out=""")
R(".difference(cut).intersection(box(604",".difference(cut2).intersection(box(604")
R("if l.length<12:continue","if l.length<2:continue")
open('scratch/build.py','w').write(s)
