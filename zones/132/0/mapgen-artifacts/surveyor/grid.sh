g(){ n=$1; shift; pts=(); for ((x=$1;x<=$3;x+=$5)); do for ((y=$2;y<=$4;y+=$5)); do pts+=($x $y); done; done
echo "== $n"; ./mg extract probe 132/0 --trim $T --at "${pts[@]}" | grep reached; }
T=plateau
g tunnelA 282 178 306 198 3; g tunnelB 306 189 318 198 3; g tunnelC 354 162 382 187 4
g cave1 258 303 270 315 3; g cave2 196 221 206 231 2; g cave3 242 213 252 223 2; g cave4 220 346 227 351 2; g hollow 281 210 286 217 1; g crag 322 242 358 278 6
T=below; g left 1061 1040 1 1 1; g strange 263 256 267 264 2
