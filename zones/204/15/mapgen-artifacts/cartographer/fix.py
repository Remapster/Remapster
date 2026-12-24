s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
# stairs become part of the one floor, so no wall is split in a straight run
r("ctx={'west","core=clean(unary_union([core,*stairs.values()]))\nassert core.is_valid\nctx={'west")
r("for a,P in stairs.items(): floor(a,'floor-L0',dp(P))\n","")
r(",*[P.exterior for P in stairs.values()]]","]")
r("((640,920),(640,936)),((856,1088),(872,1088)),","")
r("lambda x,y:x<644)","lambda x,y:x<656 and y<940)")
r("lambda x,y:y>1088)","lambda x,y:x<960 and y>1066 and (x<873 or y>1100))")
open('scratch/build.py','w').write(s)
