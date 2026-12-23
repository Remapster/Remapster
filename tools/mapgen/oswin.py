"""The Windows half of osys.py (SPEC 38). Our own code. Only osys.py imports it, and only on Windows.

It is also a program: `python oswin.py ...`, on the base Python and with nothing but its standard library, since it goes on
when mg has ended and uv has thrown mg's environment away. As `start` it is the middleman that starts a detached process and
ends at once; as `session` it is the runner that watches over a role's session, what `sh -c` is on Linux.

- A lock is one byte at FAR, long past the end of the file: others can still read what the file says.
- A detached process belongs to no job that would end it. The middleman asks to leave our job; where that job ends its
  processes and lets none go, WMI starts the middleman instead.
- A session and all it starts are in a job of the runner's: when the runner ends, however it ends, Windows ends them.
- A session's start is settled in <base>.start: the runner may only begin while the word of its own launch stands there, so
  the runner of an mg that was killed never begins beside the next one (`settle`).
"""
import contextlib
import ctypes as C
import ctypes.wintypes as W
import json
import msvcrt
import os
import shutil
import subprocess
import sys
import tempfile
import time
import types
import uuid

FAR = 1 << 30                               # where the locked byte is
PATIENCE = 5.0                              # seconds a file may be in somebody's way before that is an error
STARTS = 90.0                               # seconds a detached process may take to come up (WMI: 3 to 17)
NO_WINDOW, NEW_GROUP, BREAKAWAY, SUSPENDED, BELOW_NORMAL = 0x08000000, 0x200, 0x01000000, 0x4, 0x4000
KILL_ON_CLOSE = 0x2000
REFUSED = (5, 32, 33)                       # access denied, in use, locked: what goes away when the other has closed the file
ENDED = 1                                   # the exit code of what we end

k = C.WinDLL('kernel32', use_last_error=True)
nt = C.WinDLL('ntdll')
for _name, _res, _args in (
        ('OpenProcess', W.HANDLE, [W.DWORD, W.BOOL, W.DWORD]), ('GetCurrentProcess', W.HANDLE, []),
        ('TerminateProcess', W.BOOL, [W.HANDLE, W.UINT]), ('CloseHandle', W.BOOL, [W.HANDLE]),
        ('SetPriorityClass', W.BOOL, [W.HANDLE, W.DWORD]), ('WaitForSingleObject', W.DWORD, [W.HANDLE, W.DWORD]),
        ('GetProcessTimes', W.BOOL, [W.HANDLE] + [C.POINTER(W.FILETIME)] * 4),
        ('IsProcessInJob', W.BOOL, [W.HANDLE, W.HANDLE, C.POINTER(W.BOOL)]),
        ('CreateJobObjectW', W.HANDLE, [C.c_void_p, W.LPCWSTR]), ('OpenJobObjectW', W.HANDLE, [W.DWORD, W.BOOL, W.LPCWSTR]),
        ('AssignProcessToJobObject', W.BOOL, [W.HANDLE, W.HANDLE]), ('TerminateJobObject', W.BOOL, [W.HANDLE, W.UINT]),
        ('SetInformationJobObject', W.BOOL, [W.HANDLE, C.c_int, C.c_void_p, W.DWORD]),
        ('QueryInformationJobObject', W.BOOL, [W.HANDLE, C.c_int, C.c_void_p, W.DWORD, C.c_void_p]),
        ('LockFileEx', W.BOOL, [W.HANDLE, W.DWORD, W.DWORD, W.DWORD, W.DWORD, C.c_void_p]),
        ('UnlockFileEx', W.BOOL, [W.HANDLE, W.DWORD, W.DWORD, W.DWORD, C.c_void_p]),
        ('CreateFileW', W.HANDLE, [W.LPCWSTR, W.DWORD, W.DWORD, C.c_void_p, W.DWORD, W.DWORD, W.HANDLE]),
        ('SetFileInformationByHandle', W.BOOL, [W.HANDLE, C.c_int, C.c_void_p, W.DWORD])):
    getattr(k, _name).restype, getattr(k, _name).argtypes = _res, _args
nt.NtResumeProcess.argtypes = [W.HANDLE]
nt.NtQueryInformationProcess.argtypes = [W.HANDLE, C.c_int, C.c_void_p, W.ULONG, C.POINTER(W.ULONG)]
NONE = W.HANDLE(-1).value


def _error(path=None):
    code = C.get_last_error()
    return OSError(None, C.FormatError(code).strip(), path, code)


# ---- locks --------------------------------------------------------------------------------------------------------------

class _Overlapped(C.Structure):
    _fields_ = [('internal', C.c_size_t), ('high', C.c_size_t), ('offset', W.DWORD), ('offset_high', W.DWORD), ('event', W.HANDLE)]


def grab(fh, wait=True):
    pause = .005
    while True:
        if k.LockFileEx(msvcrt.get_osfhandle(fh.fileno()), 3, 0, 1, 0, C.byref(_Overlapped(offset=FAR))):     # exclusive, at once
            return True
        if C.get_last_error() not in (33, 997):            # another has it
            raise _error()
        if not wait:
            return False
        time.sleep(pause)                                  # not in the kernel: Ctrl-C ends the wait
        pause = min(pause * 1.5, .05)


def let_go(fh):
    k.UnlockFileEx(msvcrt.get_osfhandle(fh.fileno()), 0, 1, 0, C.byref(_Overlapped(offset=FAR)))


def holder(path):
    """The lock's own byte does not read while another process has it: so nobody has to take it to find out. Whose it is
    Windows does not say; most holders write their number at the head of the file. 0 for one that did not."""
    try:
        with open(path, 'rb', buffering=0) as fh:
            said = fh.read(40).split()
            fh.seek(FAR)
            try:
                fh.read(1)
                return None
            except PermissionError:
                pass
    except OSError:
        return None
    pid = int(said[0]) if said and said[0].isdigit() else 0
    return pid if pid and started(pid) else 0


# ---- processes ----------------------------------------------------------------------------------------------------------

@contextlib.contextmanager
def _process(pid, rights):
    """A handle of the process, or None."""
    h = k.OpenProcess(rights, False, pid)
    try:
        yield h
    finally:
        if h:
            k.CloseHandle(h)


def started(pid):
    with _process(pid, 0x1000 | 0x100000) as h:            # its data, and whether it has ended
        if not h:
            return 'unknown' if C.get_last_error() == 5 else None        # it lives, and is not ours to look at
        if k.WaitForSingleObject(h, 0) == 0:               # it has ended, and somebody still holds a handle of it
            return None
        t = [W.FILETIME() for _ in range(4)]
        if not k.GetProcessTimes(h, *map(C.byref, t)):
            return 'unknown'
        return str(t[0].dwHighDateTime << 32 | t[0].dwLowDateTime)


def command_line(pid):
    with _process(pid, 0x1000) as h:
        if not h:
            return None
        n = W.ULONG()
        nt.NtQueryInformationProcess(h, 60, None, 0, C.byref(n))
        buf = C.create_string_buffer(n.value or 1)
        if nt.NtQueryInformationProcess(h, 60, buf, n.value, C.byref(n)) != 0:
            return None
        size = int.from_bytes(buf.raw[:2], 'little')        # a UNICODE_STRING: its length, and the text at the end
        at = C.c_void_p.from_buffer(buf, C.sizeof(C.c_void_p)).value - C.addressof(buf)
        return buf.raw[at:at + size].decode('utf-16-le', 'replace')


class _Basic(C.Structure):
    _fields_ = [('process_time', C.c_int64), ('job_time', C.c_int64), ('flags', W.DWORD), ('low', C.c_size_t), ('high', C.c_size_t),
                ('processes', W.DWORD), ('affinity', C.c_size_t), ('priority', W.DWORD), ('scheduling', W.DWORD)]


class _Limits(C.Structure):
    _fields_ = [('basic', _Basic), ('io', C.c_uint64 * 6), ('memory', C.c_size_t * 4)]


class _Counts(C.Structure):
    _fields_ = [('times', C.c_int64 * 4), ('faults', W.DWORD), ('total', W.DWORD), ('active', W.DWORD), ('ended', W.DWORD)]


def _job(name=None):
    """A job that ends all in it when its last handle closes, however we end. No child inherits the handle."""
    job, x = k.CreateJobObjectW(None, name), _Limits()
    x.basic.flags = KILL_ON_CLOSE
    if not job or not k.SetInformationJobObject(job, 9, C.byref(x), C.sizeof(x)):
        raise _error()
    return subprocess.Handle(job)                          # closed when it is thrown away


def _end_job(job):
    """End all that is in the job, and wait until it has gone: until then its files cannot be moved."""
    k.TerminateJobObject(int(job), ENDED)
    x, t0 = _Counts(), time.monotonic()
    while time.monotonic() - t0 < PATIENCE:
        if not k.QueryInformationJobObject(int(job), 1, C.byref(x), C.sizeof(x), None) or not x.active:
            return
        time.sleep(.01)


def _let_go_on(p):
    """Let a process that was started suspended begin. One that does not would stand still for ever: it is ended instead."""
    code = nt.NtResumeProcess(int(p._handle))
    if code < 0:
        p.kill()
        raise OSError(f'Windows did not let it begin (NTSTATUS {code & 0xFFFFFFFF:#010x})')


def _in_job(cmd, job, flags=0, **kw):
    """Popen(cmd) in the job from its first step on, so that nothing it starts can slip out."""
    p = subprocess.Popen(cmd, creationflags=NO_WINDOW | NEW_GROUP | SUSPENDED | flags, **kw)
    if not k.AssignProcessToJobObject(int(job), int(p._handle)):
        e = _error()
        p.kill()
        raise e
    _let_go_on(p)
    return p


def spawn_group(cmd, **kw):
    job = _job()
    p = _in_job(cmd, job, **kw)
    p.job = job                                            # as long as the Popen is there, and at most as long as we are
    return p


def kill_group(p):
    _end_job(p.job)


def lower_priority():
    k.SetPriorityClass(k.GetCurrentProcess(), BELOW_NORMAL)


# ---- a process that goes on when mg has ended ---------------------------------------------------------------------------

def _python():
    """The base Python: the one of uv's environment goes with mg."""
    return [getattr(sys, '_base_executable', None) or sys.executable, '-I', '-X', 'utf8', os.path.abspath(__file__)]


def detached(cmd, cwd, log=None, env=None):
    """Start the command so that no end of ours ends it. Its number. `log`: the file its output goes to the end of."""
    def ask(**more):
        p = subprocess.run([*_python(), 'start'], input=json.dumps({**spec, **more}), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           text=True, encoding='utf-8', env=env, creationflags=NO_WINDOW)
        return p.stdout.strip() or p.stderr.strip()[-500:] or f'exit {p.returncode}'
    spec = {'cmd': cmd, 'cwd': cwd, 'log': log}
    said = first = ask()
    if first in ('job', 'unsure'):
        said = _by_wmi(json.dumps({**spec, 'unsure': True}), env)
        if first == 'unsure' and not said.isdigit() and said != NOTHING:        # here after all; not when WMI may still start it
            said = ask(unsure=True)
    if not said.isdigit():
        raise OSError(f'cannot start {cmd[0]}: {said}')
    return int(said)


def spawn(args, cwd, log):
    """Our packages are in an environment that uv throws away when mg ends: this process gets its own from uv."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'python-version'), encoding='ascii') as fh:
        version = fh.read().strip()
    uv = os.environ.get('UV') or shutil.which('uv')
    if not uv:
        raise OSError('no uv on PATH')
    return types.SimpleNamespace(pid=detached([uv, 'run', '-q', '--python', version, '--with-requirements', os.path.join(
        here, 'requirements.txt'), 'python', *args], cwd, os.path.abspath(log)))


NOTHING = 'WMI started nothing'
WMI = """$e = [string[]](Get-ChildItem Env: | ForEach-Object { "$($_.Name)=$($_.Value)" })
$s = New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{ShowWindow=[uint16]0; EnvironmentVariables=$e}
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine=$env:MAPGEN_WMI; ProcessStartupInformation=$s}
"$($r.ReturnValue)"
"""


def _by_wmi(spec, env):
    """The middleman started by Windows' own service, which is in no job of ours. It gets what we have in our environment, and
    says the number in a file."""
    with tempfile.TemporaryDirectory(prefix='mapgen-start-', ignore_cleanup_errors=True) as d:
        ask, answer = os.path.join(d, 'ask'), os.path.join(d, 'answer')
        with open(ask, 'w', encoding='utf-8') as fh:
            fh.write(spec)
        line = subprocess.list2cmdline([*_python(), 'start', ask, answer])
        p = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', WMI], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', stdin=subprocess.DEVNULL, creationflags=NO_WINDOW,
                           env={**(os.environ if env is None else env), 'MAPGEN_WMI': line})
        if p.stdout.strip() != '0':
            return f'WMI says {p.stdout.strip() or p.stderr.strip()[-300:]}'
        t0 = time.monotonic()
        while time.monotonic() - t0 < STARTS and not os.path.exists(answer):
            time.sleep(.05)
        with contextlib.suppress(OSError), reading(answer) as fh:
            return fh.read().strip()
        return NOTHING


def _start(spec):
    """The middleman: start it outside of our job and say its number; 'job' when it would be in one that ends it. 'unsure' when
    our job lets none go and ends nothing: Windows does not say what a job around it does. With spec['unsure'] that will do."""
    n, flags = subprocess.DEVNULL, NO_WINDOW | NEW_GROUP | SUSPENDED
    with open(spec['log'], 'a', encoding='utf-8') if spec['log'] else contextlib.nullcontext(n) as out:
        kw = {'cwd': spec['cwd'], 'stdin': n, 'stdout': out, 'stderr': out}
        try:
            p, left = subprocess.Popen(spec['cmd'], creationflags=flags | BREAKAWAY, **kw), True
        except PermissionError:                            # the job lets none go
            p, left = subprocess.Popen(spec['cmd'], creationflags=flags, **kw), False
    inside, x = W.BOOL(), _Limits()
    k.IsProcessInJob(int(p._handle), None, C.byref(inside))
    if inside:      # one it could not leave: ours, whose limits we can read; or, having left ours, one around it, unknown
        known = not left and k.QueryInformationJobObject(None, 9, C.byref(x), C.sizeof(x), None)
        if not known or x.basic.flags & KILL_ON_CLOSE:
            p.kill()
            return 'job'
        if not spec.get('unsure'):
            p.kill()
            return 'unsure'
    _let_go_on(p)
    return str(p.pid)


# ---- a role's session ---------------------------------------------------------------------------------------------------

def _wait_for(look, pid, start, limit=STARTS):
    """Wait until `look()` says something, while the process lives. What it said, or None. `start` None: it had ended already."""
    t0 = time.monotonic()
    while time.monotonic() - t0 < limit:
        lives = start is not None and started(pid) == start
        got = look()
        if got or not lives:
            return got
        time.sleep(.02)
    return None


def _says(path):
    """The lines of a launch's <base>.start after its first."""
    try:
        with reading(path) as fh:
            return fh.read().splitlines()[1:]
    except OSError:
        return []


def _number(base):
    try:
        with reading(base + '.pid') as fh:
            return fh.read().split()
    except OSError:
        return []


@contextlib.contextmanager
def _settling(base):
    """<base>.start, held: who has it decides whether the session begins."""
    with open(base + '.start', 'a+', encoding='utf-8') as fh:
        grab(fh)
        try:
            fh.seek(0)
            yield fh
        finally:
            fh.flush()
            let_go(fh)


def settle(base):
    """What an mg that was killed in the middle of a launch left: when this returns, that session has begun and <base>.pid is
    there, or it never will."""
    if os.path.exists(base + '.start'):
        with _settling(base) as fh:
            fh.truncate(0)


def launch_session(cmd, cwd, base, done, ticket=None, guard=None, env=None):
    word = uuid.uuid4().hex
    with _settling(base) as fh:
        fh.truncate(0)
        fh.write(json.dumps({'word': word, 'cmd': cmd, 'cwd': cwd, 'done': done, 'ticket': ticket and os.path.abspath(ticket.name),
                             'guard': guard and os.path.abspath(guard)}) + '\n')
    pid = detached([*_python(), 'session', base, word], os.path.dirname(_python()[0]), env=env)
    start = started(pid)
    if ticket and _wait_for(lambda: 'ready' in _says(base + '.start'), pid, start):
        let_go(ticket)                                     # under the runner's guard: it takes it now
    if not _wait_for(lambda: _number(base)[:1] == [str(pid)], pid, start):
        said = ' '.join(_says(base + '.start'))
        settle(base)
        if _number(base)[:1] != [str(pid)]:                # not at the last moment either
            raise OSError(f'the session did not start: {said or "its runner ended without a word"}')
    return pid


def _put(path, text):
    with open(path + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    replace(path + '.tmp', path)


def _tell(base, text):
    with contextlib.suppress(OSError), open(base + '.start', 'a', encoding='utf-8') as fh:
        fh.write(text + '\n')


def _job_name(pid, start):
    return f'Local\\mapgen-session-{pid}-{start}'


@contextlib.contextmanager
def _held(path):
    if not path:
        yield
        return
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'a', encoding='utf-8') as fh:
        grab(fh)
        try:
            yield
        finally:
            let_go(fh)


def _session(base, word):
    """The runner: take the ticket over, say our number, run the command in our job, give the ticket up, say it is done."""
    try:
        with reading(base + '.start') as fh:
            spec = json.loads(fh.readline())
    except (OSError, ValueError):                          # settled before we were up
        return
    if spec['word'] != word:
        return
    ticket, me = None, os.getpid()
    with _held(spec['ticket'] and spec['guard']):          # nobody looks at the tickets until it has its new owner
        if spec['ticket']:
            try:
                ticket = updating(spec['ticket'])
            except OSError as e:                           # mg died, and its ticket went with it
                return _tell(base, f'its ticket is gone ({e})')
            _tell(base, 'ready')
            t0 = time.monotonic()
            while not grab(ticket, wait=False):            # mg lets go of it now, or has died and it is free
                if time.monotonic() - t0 > PATIENCE * 2:
                    return _tell(base, 'mg did not hand its ticket over')
                time.sleep(.005)
        job = _job(_job_name(me, started(me)))
        with _settling(base) as fh:
            try:
                mine = json.loads(fh.readline())['word'] == word
            except (ValueError, KeyError):
                mine = False
            if not mine:                                   # another launch, or none is wanted any more
                return
            _put(base + '.pid', f'{me} {started(me)}\n')
    with open(base + '.json', 'wb') as out, open(base + '.err', 'wb') as err:
        try:
            code = _in_job(spec['cmd'], job, cwd=spec['cwd'], stdin=subprocess.DEVNULL, stdout=out, stderr=err).wait()
        except OSError as e:                               # as sh says it: 127 for one that is not there
            err.write(f'{spec["cmd"][0]}: {e}\n'.encode())
            code = 127 if isinstance(e, FileNotFoundError) else 126
    _end_job(job)                                          # what it left running has the sandbox open
    if ticket:
        with contextlib.suppress(OSError):                 # whatever is wrong with the ticket: the work is done, and .done says so
            if not code:                                   # one that ended well takes it away; another leaves it for its retry
                with _held(spec['guard']):
                    ticket.truncate(0)                     # one that cannot be removed says nothing: the next look clears it
                    remove(spec['ticket'])
        ticket.close()
    with contextlib.suppress(OSError):
        remove(base + '.start')
    _put(spec['done'], f'{code}\n')


def kill_tree(pid, start):
    if not start or started(pid) != start:                 # gone, and all it had with it
        return
    job = k.OpenJobObjectW(0x4 | 0x8, False, _job_name(pid, start))      # to look at it and to end it
    with _process(pid, 0x1 | 0x100000) as h:
        if not h:
            raise _error()
        k.TerminateProcess(h, ENDED)                       # first: it is not to say that the session is done
        k.WaitForSingleObject(h, 5000)
    if job:
        _end_job(job)
        k.CloseHandle(job)


# ---- files --------------------------------------------------------------------------------------------------------------

def patient(do):
    """Do it again, for PATIENCE at most, while somebody has the file open."""
    t0, pause = time.monotonic(), .005
    while True:
        try:
            return do()
        except PermissionError as e:
            if e.winerror not in (None, *REFUSED) or time.monotonic() - t0 > PATIENCE:
                raise
        time.sleep(pause)
        pause = min(pause * 1.3, .03)


def _delete_handle(path):
    """A handle to rename or delete it with, that keeps nobody from reading or writing it."""
    h = k.CreateFileW(path, 0x10000 | 0x100000, 7, None, 3, 0x02200000, None)         # not through a link; also a folder
    if h == NONE:
        raise _error(path)
    return h


def _set(path, kind, info):
    h = _delete_handle(path)
    try:
        if not k.SetFileInformationByHandle(h, kind, C.byref(info), C.sizeof(info)):
            raise _error(path)
    finally:
        k.CloseHandle(h)


def _rename_over(src, dst):
    """Rename in one step over what is there, also when that is read-only. Its other hardlinks stay as they are."""
    name = os.path.abspath(dst).encode('utf-16-le', 'surrogatepass')       # its length is in bytes, and an emoji has four

    class Rename(C.Structure):
        _fields_ = [('flags', W.DWORD), ('root', W.HANDLE), ('size', W.DWORD), ('name', C.c_ubyte * (len(name) + 2))]
    _set(os.path.abspath(src), 22, Rename(0x1 | 0x2 | 0x40, None, len(name), (C.c_ubyte * (len(name) + 2))(*name)))


def replace(src, dst):
    def once():
        try:
            _rename_over(src, dst)
        except OSError as e:
            if e.winerror in REFUSED or not os.path.exists(src):
                raise
            if os.path.exists(dst):                        # a file system without this kind of rename
                os.chmod(dst, 0o644)
            os.replace(src, dst)
    patient(once)


def remove(path):
    def once():
        try:
            _set(os.path.abspath(path), 21, W.DWORD(0x1 | 0x2 | 0x10))          # also a read-only one, its hardlinks untouched
        except OSError as e:
            if e.winerror in (2, 3, *REFUSED):
                raise
            os.chmod(path, 0o644)
            os.remove(path)
    patient(once)


def rename(src, dst):
    patient(lambda: os.rename(src, dst))


def rmtree(folder, ignore_errors=False):
    def again(do, path, e):
        """What rmtree could not do, once more and with patience."""
        if not isinstance(e, PermissionError):
            if ignore_errors or isinstance(e, FileNotFoundError) and path != folder:
                return
            raise e
        try:
            if do in (os.unlink, os.remove):
                remove(path)
            else:
                if do is os.rmdir:                         # a read-only folder does not go
                    os.chmod(path, 0o755)
                patient(lambda: do(path))
        except OSError:
            if not ignore_errors:
                raise
    shutil.rmtree(folder, onexc=again)


def _open_shared(path, flags):
    """For open(): a file that others may replace or delete while we have it open."""
    write = flags & os.O_RDWR
    h = k.CreateFileW(path, 0xC0000000 if write else 0x80000000, 7, None, 2 if flags & os.O_TRUNC else 3, 0x80, None)
    if h == NONE:
        raise _error(path)
    return msvcrt.open_osfhandle(h, flags)


def reading(path, encoding='utf-8', errors=None):
    return patient(lambda: open(path, encoding=encoding, errors=errors, opener=_open_shared))


def updating(path):
    return patient(lambda: open(path, 'r+', encoding='utf-8', opener=_open_shared))


def creating(path):
    return patient(lambda: open(path, 'w+', encoding='utf-8', opener=_open_shared))


def main(argv):
    if argv[0] == 'start':
        if argv[1:]:
            with open(argv[1], encoding='utf-8') as fh:
                spec = json.load(fh)
        else:
            spec = json.loads(sys.stdin.buffer.read())
        try:
            said = _start(spec)
        except OSError as e:
            said = str(e)
        if argv[1:]:
            _put(argv[2], said)
        else:
            sys.stdout.buffer.write(said.encode())
    else:
        _session(*argv[1:])


if __name__ == '__main__':
    main(sys.argv[1:])
