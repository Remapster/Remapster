s=open('scratch/w.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("which shows both kinds the game has. Without posts (","which shows both kinds the game has: a low, stepped one with slim columns, and a high one with a thick round post at each corner. The low one, without posts (")
r("With posts: the same,","The high one, with posts: the same,")
r("The three in the chambers have posts, the two in the great hall have none.","Those at (960, 928), (1088, 928) and (1066, 1034) have posts; those at (1024, 864) and (981, 1034) have none.")
open('scratch/w.py','w').write(s)
p='out/report.md'; t=open(p).read()
a="because it shows both kinds and follows L-01."
assert a in t
t=t.replace(a,"because it shows both kinds (low with slim columns, high with thick posts) and follows L-01.")
open(p,'w').write(t)
