p='scratch/fin.py'; s=open(p).read()
for a,b in [
("The data has no floor there: the upper floor","The data has no level ground there: the upper floor"),
("at (916, 840). The game","at (916, 840). The walkable data does run on over that slope, as it does over every hill's foot here. The game"),
("run from about (912, 818) down to meet","run from about (917, 822) by (914, 829) and (913, 838) to meet"),
('"cell":"E-7/c4"','"cell":"E-7/b4"'),('"cell":"G-7/a3"','"cell":"G-7/b3"'),
("Ten are open ends in the north, where the data stops, and are right. Three are the blunt ends in the finding, which has a fourth that lint does not list.","Eleven are open ends in the north, where the data stops, and are right. Two are blunt ends in the finding, which has two more that lint does not list."),
]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
