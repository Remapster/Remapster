s=open('scratch/build.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("A((714,1272),None,0,145)","A((750,1298),None,1,60).A((714,1272),None,1,60)")
r("P(714,776).A((778,709),None,0,145)","P(714,776).A((750,750),None,1,60).A((778,709),None,1,60)")
r("A((1334,779),None,0,145)","A((1298,750),None,1,60).A((1334,779),None,1,60)")
r("L((704,851)).A((723,832),SPN,0,WR)","L((704,851)).A((723,832),SPN,1,WR)")
# the ring's wall goes on to the hall wall; the floor ring ends at x 704
r("w('wall-tb488a',rn)","w('wall-tb488a',P(761,832).A((719,887),SPN,0,RR))")
r("w('wall-tf6708',rs)","w('wall-tf6708',P(761,1216).A((719,1161),SPS,1,RR))")
open('scratch/build.py','w').write(s)
