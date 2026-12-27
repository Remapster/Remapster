g(){ pts=(); for y in $(seq $2 $5 $4); do for x in $(seq $1 $5 $3); do pts+=($x $y); done; done
./mg extract probe 270/1 --trim caves --at "${pts[@]}" | grep unreached | sed -E 's/ \| (h|noth).*//' ; }
echo NW; g 133 82 155 128 3
echo SW; g 133 410 157 451 3
echo NE; g 433 124 455 148 3
echo YO; g 299 218 314 239 3
echo SE; g 398 428 422 451 4
