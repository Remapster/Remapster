import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/"out/decor.svg"
s=p.read_text()
def rep(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("M999,891 L1008,893 L1015,888 L1021,880 L1020,874 L1018,869","M999,891 L1003,893 L1008,893 L1012,891 L1016,887 L1020,882 L1021,878 L1020,873 L1018,869",2)
rep("M1099,868 L1097,876 L1099,882 L1105,888 L1114,888","M1099,868 L1097,872 L1097,877 L1099,882 L1102,886 L1106,888 L1110,889 L1114,888",2)
P={"east":"M1165,1036 L1171,1034 L1177,1034 L1182,1036 L1185,1039 L1187,1043 L1187,1048 L1180,1052 L1174,1051 L1170,1048 L1166,1046 L1162,1045 L1164,1043 Z",
"south-west":"M916,1056 L923,1057 L923,1062 L922,1066 L919,1070 L914,1073 L909,1068 L912,1065 L915,1060 Z",
"far-south-west":"M864,1108 L863,1112 L858,1115 L852,1113 L849,1110 L846,1106 L852,1101 L855,1104 L859,1106 Z"}
m='<path id="stairs.slope-west-1"'
rep(m,"".join(f'<path id="water.pond-{k}" data-layer="water" class="rm-f-pond" d="{d}"/>\n' for k,d in P.items())+m,1)
p.write_text(s)
