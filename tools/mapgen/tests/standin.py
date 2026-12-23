"""Stand-ins for programs (claude) that run on every system, and the end of a session as a machine that goes down ends it."""
import glob
import io
import os
import shutil
import signal
import subprocess
import sys
import zipfile

from tools.mapgen import osys

# what claude.exe does on Windows: run the script beside it by its first line, read at every start, so that a test can rewrite it
MAIN = r'''import os, subprocess, sys
script = os.path.splitext(sys.argv[0])[0]
with open(script, encoding='utf-8') as fh:
    first = fh.readline()
if 'python' in first:
    sys.exit(subprocess.run([sys.executable, script, *sys.argv[1:]]).returncode)
sys.exit(subprocess.run([r'{sh}', script.replace('\\', '/'), *sys.argv[1:]]).returncode)
'''


def _launcher():
    """The start of a small .exe that runs the zip behind it with Python: pip's, which comes with every Python."""
    import ensurepip
    wheel, = glob.glob(os.path.join(glob.escape(os.path.dirname(ensurepip.__file__)), '_bundled', 'pip-*.whl'))
    with zipfile.ZipFile(wheel) as z:
        return z.read('pip/_vendor/distlib/t64.exe')


def program(path, text):
    """The script `text` (with its #! line) as a program that `path` starts."""
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    os.chmod(path, 0o755)
    if osys.WINDOWS:
        git = subprocess.run(['git', '--exec-path'], capture_output=True, text=True, check=True).stdout.strip()
        sh = os.path.normpath(os.path.join(git, '..', '..', '..', 'usr', 'bin', 'sh.exe'))
        z = io.BytesIO()
        with zipfile.ZipFile(z, 'w') as out:
            out.writestr('__main__.py', MAIN.replace('{sh}', sh))
        with open(path + '.exe', 'wb') as fh:
            fh.write(_launcher() + f'#!"{sys.executable}"\n'.encode() + z.getvalue())


def _sh():
    """How a sh script is run: on Windows by Git Bash, as the sessions of Claude Code run it."""
    if not osys.WINDOWS:
        return []
    from tools.mapgen import ops
    return [ops.git_bash(shutil.which('git'))]


SH = _sh()


def sh_path(*parts):
    """A path as it stands in our sh scripts: with / on Windows too."""
    return os.path.join(*parts).replace(os.sep, '/')


def script(path, text):
    """The sh script `text` at `path`."""
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(f'#!/bin/sh\n{text}\n')
    os.chmod(path, 0o755)


def kill(pid):
    """A session (osys.launch_session) ends with all it started, at once and without a word."""
    if osys.WINDOWS:
        osys.kill_tree(pid, osys.started(pid))
    else:
        os.killpg(pid, signal.SIGKILL)
