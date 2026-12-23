p(){ echo "== $1"; shift; ./mgpy measure.py line "$@" | head -14; }
p "W loop L" 846 965 882 965
p "W loop R" 910 965 946 965
p "N square" 974 891 1010 891
p "NE loop up" 1083 846 1083 882
p "NE loop low" 1083 910 1083 946
p "E square" 1157 974 1157 1010
p "SE loop L" 1102 1083 1138 1083
p "SE loop R" 1166 1083 1202 1083
p "W square" 891 1038 891 1074
p "S square" 1038 1157 1074 1157
