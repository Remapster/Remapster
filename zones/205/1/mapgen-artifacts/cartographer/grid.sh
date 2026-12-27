name=$1; x0=$2; y0=$3; x1=$4; y1=$5
for y in $(seq $y0 4 $y1); do for x in $(seq $x0 4 $x1); do echo "$x $y"; done; done | xargs -P 6 -L1 bash -c 'v=$(./mg view 205 1 --at $0,$1 --yaw 0 --size 64x48 --out scratch/g/t_$0_$1.png 2>/dev/null | grep "floors here" | grep -oE -- "-?[0-9.]+ L[01]" | tr -d " " | paste -sd/); echo "$0 $1 ${v:-.}"' > scratch/g/$name.txt
