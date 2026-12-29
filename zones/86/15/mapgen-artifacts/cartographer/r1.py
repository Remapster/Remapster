import re
f='scratch/build.py'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# outer rock walls only, open at the mouths
r(' 1249,889 1242,889 1236,882 1234,874',' 1249,889 1242,889')
r(' 1032,1112 1036,1106 1043,1103\'',' 1032,1112\'')
r(' 943,929 947,931 945,937 940,942\'',' 943,929 947,931\'')
r(' data-pit="1" d="{D(p,1)}"',' d="{D(p)}"')
# floor ends at the shores
s=re.sub(r'lipNE=.*','lipNE=[(1220,870),(1220,872),(1222,885),(1232,893),(1242,889)]',s)
s=re.sub(r'lipSE=.*','lipSE=[(1050,1093),(1036,1093),(1027,1103),(1030,1112)]',s)
s=re.sub(r'lipNW=.*','lipNW=[(934,948),(941,951),(948,947),(952,941),(950,932)]',s)
r("F=seq(","ends={(1224,870),(1232,866),(1054,1103),(1032,1112),(932,943),(947,931)}  # wall points past a shore\nF=[q for q in seq(")
r("'wall-tf57b9')\nD=","'wall-tf57b9') if q not in ends]\nD=")
open(f,'w').write(s)
