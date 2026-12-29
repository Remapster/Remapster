set -e
st(){ ./mgpy svgq.py add "$1" "<path id=\"$2\" data-layer=\"stairs\" class=\"rm-s-stair\" d=\"$3\"/>"; }
v(){ local d=""; for y in $3 $4 $5 $6 $7; do d="$d M$1,$y L$2,$y"; done; echo "${d# }"; }
h(){ local d=""; for x in $3 $4 $5 $6 $7; do d="$d M$x,$1 L$x,$2"; done; echo "${d# }"; }
st west-halls stairs-north-west "$(v 954 966 918 923 928 933 938)"
st east-halls stairs-north-east "$(v 1082 1094 918 923 928 933 938)"
st centre-halls stairs-centre "$(v 1018 1030 1110 1115 1120 1125 1130)"
st west-halls stairs-south-west "$(h 1242 1254 886 891 896 901 906)"
st east-halls stairs-south-east "$(h 1242 1254 1142 1147 1152 1157 1162)"
pf(){ ./mgpy svgq.py add $1 "<path id=\"$2\" data-layer=\"decorations\" class=\"rm-s-decoration\" d=\"M$(($3-10)),$(($4-10)) L$(($3+10)),$(($4-10)) L$(($3+10)),$(($4+10)) L$(($3-10)),$(($4+10)) Z\"/>"
./mgpy svgq.py add $1 "<circle id=\"$2-disc\" data-layer=\"decorations\" class=\"rm-s-decoration\" cx=\"$3\" cy=\"$4\" r=\"6\"/>"; }
pf west-halls platform-west 832 928
pf east-halls platform-east 1216 928
pf centre-halls platform-centre 1024 1056
