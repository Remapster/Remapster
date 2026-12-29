p(){ echo "## $*"; ./mgpy measure.py profile "$@"; }
p 1024 750 1024 786 | head -60
