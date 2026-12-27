s=open("scratch/build.py").read()
s=s.replace(',"floor-L0","rm-f-paper")',',"floor-L0")').replace(',"walls","rm-s-trail")',')')
s=s.replace(' ln("wall-t2931d",',' ln("wall-1",P("1072,932 1095,933"),"walls-hidden"),ln("wall-2",P("1082,987 1103,987"),"walls-hidden"),\n ln("wall-t2931d",',1)
open("scratch/build.py","w").write(s)
