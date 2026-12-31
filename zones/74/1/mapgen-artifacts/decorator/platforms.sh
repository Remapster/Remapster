set -e
ids=()
for k in nw ne sw se; do ids+=(teleporter-$k-base teleporter-$k-pad); for n in 1 2 3 4; do ids+=(teleporter-$k-post-$n); done; done
./mgpy svgq.py rm -f out/decor.svg "${ids[@]}" || ./mgpy svgq.py rm "${ids[@]}"
add(){ ./mgpy svgq.py add $1 "<use id=\"teleporter-$2\" data-layer=\"landmarks\" href=\"#rm-teleporter-aht-urhgan\" x=\"$(($3-10))\" y=\"$(($4-10))\" width=\"20\" height=\"20\"/>"; }
add northwest-halls nw 832 960
add northeast-halls ne 1088 960
add southwest-halls sw 832 1216
add southeast-halls se 1088 1216
