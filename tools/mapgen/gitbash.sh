# Sourced by `mg` and `mgpy` on Windows, where Claude Code runs its commands in Git Bash (SPEC 38). Not on Linux or macOS.
# Git Bash rewrites what looks like a Unix path to it when it starts a Windows program: '</g>' would arrive as
# <C:/Program Files/Git/g>. So it leaves all arguments alone here (uv and Python are Windows programs), and only what is a
# path of a drive (/c/work, also behind --into=) or in /tmp becomes the Windows path of it. Text that begins with one
# ("/c/x: wrong?") has a character that no Windows path has, and cygpath would put another in its place.
_n=$#
while [ "$_n" -gt 0 ]; do
  _a=$1; shift; _n=$((_n - 1)); _o=
  case $_a in --*=/*) _o=${_a%%=*}=; _a=${_a#*=} ;; esac
  case $_a in
    *[':"<>|?*'[:cntrl:]]*) ;;
    /dev/null) _a=NUL ;;
    /tmp | /tmp/*) _a=$(cygpath -m -- "$_a") ;;
    /[A-Za-z]/*) _d=${_a#/}; [ ! -d "/${_d%%/*}/" ] || _a=$(cygpath -m -- "$_a") ;;
  esac
  set -- "$@" "$_o$_a"
done
MSYS2_ARG_CONV_EXCL='*'; export MSYS2_ARG_CONV_EXCL      # mg takes it away again for what it starts (cli.main)
