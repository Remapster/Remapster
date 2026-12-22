"""What differs between Linux (and macOS) and Windows, in one place (SPEC 38). Our own code; it imports nothing of mapgen.

Everything else of mapgen calls these and never looks at the system itself for them: locks, whether a process lives, starting
and ending processes, replacing a file, the folder one computer's checkouts share, free memory. The Windows half is not
written yet: there a function marked `_no_windows` ends the command and says which one is missing, instead of doing nothing.

What checkouts of other versions on the same computer rely on, and so stays as it is on Linux: the lock is an flock on the file
itself (`flock <path>` by hand is the same one), the paths in /tmp, a ticket's name and text (places.py), the `sh -c` line of a
session and the files it leaves (.pid, .json, .err, .done).

For the Windows half (tried on Windows 11, 2026-12-22): a lock is one byte far past the end of the file, as others may not read
a locked byte. A child does not inherit a lock. A process that is to outlive us is started by a middleman that ends at once, so
only its number comes back, and the number it writes itself is the one that counts; one that needs our packages goes through uv
again. os.replace is refused while anyone reads the target, which short retries mend, and always when the target is read-only.
"""
import contextlib
import functools
import os
import shlex
import signal
import subprocess
import sys
import time

WINDOWS = os.name == 'nt'
MACOS = sys.platform == 'darwin'
LINUX = sys.platform.startswith('linux')
MAX_ARG = 24_000 if WINDOWS else 100_000    # bytes of one argument (Linux allows 128 KiB, Windows 32,767 characters in all)


class Missing(SystemExit):
    """The Windows half of a function is not written."""


class Held(Exception):
    """Another process has the lock."""


def _no_windows(f):
    @functools.wraps(f)
    def checked(*args, **kw):
        if WINDOWS:
            raise Missing(f'mapgen cannot do this on Windows yet: osys.{f.__name__} is missing there '
                          f'({f.__doc__.split(". ")[0].rstrip(".")})')
        return f(*args, **kw)
    return checked


# ---- locks --------------------------------------------------------------------------------------------------------------

@_no_windows
def grab(fh, wait=True):
    """Take the exclusive lock on an open file. It holds until `let_go`, or until the file is closed by all who have it. False
    when `wait` is off and another has it. Its text and position stay as they are."""
    import fcntl
    try:
        fcntl.flock(fh, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
    except BlockingIOError:
        return False
    return True


@_no_windows
def let_go(fh):
    """Give up the lock on an open file."""
    import fcntl
    fcntl.flock(fh, fcntl.LOCK_UN)


@contextlib.contextmanager
def lock(path, wait=True):
    """The exclusive lock on the file `path`, made when it is not there. Held when `wait` is off and another has it."""
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'a') as fh:                   # closed, and so unlocked, whatever happens
        if not grab(fh, wait):
            raise Held(path)
        yield


@_no_windows
def holder(path):
    """The number of the process that has the lock on a file. None when nobody has it or the system does not say. It never takes
    the lock to find out: a `mapgen run` that found it taken would stop."""
    try:
        st = os.stat(path)
        with open('/proc/locks', encoding='utf-8') as fh:
            rows = [x.split() for x in fh]
        # "1: FLOCK ADVISORY WRITE <pid> <major>:<minor>:<inode> 0 EOF"; a waiter's row has "->" after its number
        return next((int(x[4]) for x in rows if len(x) > 5 and x[1] == 'FLOCK'
                     and x[5] == f'{os.major(st.st_dev):02x}:{os.minor(st.st_dev):02x}:{st.st_ino}'), None)
    except (OSError, ValueError):
        return None


# ---- processes ----------------------------------------------------------------------------------------------------------

def detaches():
    """Whether mg can start a process here that goes on when mg has ended: a session, the watch page, the progress notes."""
    return not WINDOWS


@_no_windows
def started(pid):
    """When a process started, as text, to tell it from a later one with its number. None when it is gone; 'unknown' when it
    lives and the system does not say since when."""
    with contextlib.suppress(ChildProcessError, OSError):
        if os.waitpid(pid, os.WNOHANG)[0] == pid:  # our own child, ended
            return None
    try:
        with open(f'/proc/{pid}/stat', encoding='utf-8') as fh:
            rest = fh.read().rsplit(')', 1)[1].split()
        return None if rest[0] == 'Z' else rest[19]
    except OSError:
        pass
    if os.path.isdir('/proc/self'):
        return None
    try:
        os.kill(pid, 0)
        return 'unknown'
    except OSError:
        return None


def alive(pid, start):
    """Whether the process that `started` said this of still runs."""
    return started(pid) == start


@_no_windows
def command_line(pid):
    """The command line of a process. None when the system does not say."""
    try:
        with open(f'/proc/{pid}/cmdline', encoding='utf-8', errors='replace') as fh:
            return ' '.join(x for x in fh.read().split('\0') if x)
    except OSError:
        return None


@_no_windows
def spawn(args, cwd, log):
    """Start Python with these arguments as a process that goes on when mg has ended. What it prints goes to the end of the file
    `log`. Returns it, with its `pid`; nothing else of it is promised on every system."""
    with open(log, 'a', encoding='utf-8') as fh:
        return subprocess.Popen([sys.executable, *args], cwd=cwd, start_new_session=True, stdin=subprocess.DEVNULL, stdout=fh,
                                stderr=fh)


@_no_windows
def spawn_group(cmd, **kw):
    """Start a child that mg waits for and that `kill_group` can end with all it started. Returns its Popen; `kw` are Popen's."""
    return subprocess.Popen(cmd, start_new_session=True, **kw)


@_no_windows
def kill_group(p):
    """End a child of `spawn_group` and all it started, at once."""
    with contextlib.suppress(OSError):
        os.killpg(p.pid, signal.SIGKILL)


@_no_windows
def lower_priority():
    """Let everything else on the computer go before this process."""
    with contextlib.suppress(OSError):
        os.nice(10)


@_no_windows
def launch_session(cmd, cwd, base, done, ticket=None, guard=None, env=None):
    """Start a role's session, the command `cmd`, so that it goes on when mg has ended. Returns the number of the process that
    watches over it: what `started` and `kill_tree` take. That process writes its number and start into <base>.pid, sends the
    output to <base>.json and .err, and at the end writes the exit code into `done`, which appears whole or not at all.

    `ticket`: the open file whose lock mg holds for the session (places.py). From when this returns until the session has ended
    the watching process has the lock, and nobody finds it free in between; mg closes its copy then. A session that ended well
    has its ticket removed, before `done` appears. `guard`: the lock file under which all others look at the tickets. Here the
    lock is inherited and nobody needs it; where it has to be handed over, that happens under this lock (mg must not hold it)."""
    pid = base + '.pid'
    gone = f'[ $c = 0 ] && rm -f {shlex.quote(ticket.name)}; ' if ticket else ''
    sh = (f'echo $$ $(cut -d" " -f22 /proc/$$/stat 2>/dev/null) > {shlex.quote(pid)}; '
          # stdin is the ticket: the shell alone holds it, and lets go before it says the session is done
          # one that ended well takes the ticket away; another leaves it for its retry (places.py)
          f'{shlex.join(cmd)} < /dev/null > {shlex.quote(base + ".json")} 2> {shlex.quote(base + ".err")}; '
          f'c=$?; {gone}echo $c > {shlex.quote(done + ".tmp")}; exec < /dev/null; mv {shlex.quote(done + ".tmp")} {shlex.quote(done)}')
    return subprocess.Popen(['sh', '-c', sh], cwd=cwd, start_new_session=True, stdin=ticket or subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env).pid


@_no_windows
def kill_tree(pid, start):
    """End the process of `launch_session` and the session with it. It is asked first, and killed when it still runs after 5 s.
    `start`: what `started` says of it."""
    for sig in (signal.SIGTERM, signal.SIGKILL):
        with contextlib.suppress(OSError):
            os.killpg(pid, sig)
        t0 = time.time()
        while time.time() - t0 < 5 and start and alive(pid, start):
            time.sleep(0.05)


# ---- files and the computer ---------------------------------------------------------------------------------------------

def replace(src, dst):
    """os.replace: `dst` is the old file or the whole new one. (On Windows it still fails while anyone has `dst` open.)"""
    os.replace(src, dst)


def machine_dir():
    """The folder of what all checkouts on this computer share: the locks, the slots, the watch page's."""
    if WINDOWS:                                   # \tmp would be another folder on each drive
        return os.path.join(os.environ.get('LOCALAPPDATA') or os.path.expanduser('~\\AppData\\Local'), 'Remapster')
    return '/tmp'


def memory_gb(path='/proc/meminfo'):
    """(all, free) memory in GB: free is what a new process can have. Either is None where the system does not say.
    Windows asks GlobalMemoryStatusEx, macOS says only all of it."""
    if WINDOWS:
        import ctypes

        class Status(ctypes.Structure):
            _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong)] + \
                       [(k, ctypes.c_ulonglong) for k in ('total', 'free', 'pagefile', 'freepagefile', 'virtual',
                                                          'freevirtual', 'freeextended')]
        m = Status(dwLength=ctypes.sizeof(Status))
        return (m.total / 1000 ** 3, m.free / 1000 ** 3) if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)) \
            else (None, None)
    got = {}
    try:
        with open(path, encoding='ascii') as fh:
            for line in fh:
                key, _, rest = line.partition(':')
                if key in ('MemTotal', 'MemAvailable'):
                    got[key] = int(rest.split()[0]) * 1024 / 1000 ** 3
    except (OSError, ValueError, IndexError):
        pass
    if 'MemTotal' not in got and MACOS:
        with contextlib.suppress(OSError, ValueError, subprocess.SubprocessError):
            got['MemTotal'] = int(subprocess.run(['sysctl', '-n', 'hw.memsize'], capture_output=True, text=True,
                                                 timeout=10).stdout) / 1000 ** 3
    return got.get('MemTotal'), got.get('MemAvailable')


def free_gb(path='/proc/meminfo'):
    """Memory a new process can have, in GB, or None where the system does not say."""
    return memory_gb(path)[1]
