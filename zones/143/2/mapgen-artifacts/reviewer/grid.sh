p=$1; f=$(./mg view 143/2 0 --at $p --yaw 180 --size 16x16 --out views/g_${p/,/_}.png 2>&1 | grep 'floors here' | grep -oE '[0-9.]+ (L[0-9]|main)' | tr '\n' ';'); echo "$p|$f"
