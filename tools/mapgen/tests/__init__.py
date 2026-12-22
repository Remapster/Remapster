"""The mapgen test suite. It never writes into the configured work root: importing this package redirects the
repository's own work root (bundle.work_root for this checkout) to a temporary folder, removed at exit. Tests that
build a temporary repository keep that repository's own work root. Nor does it look into the machine's folder for the
places of role agents, where the tickets of real sessions are: a repository without `agentPlaces`, or one that is
already removed, has a folder in there too. That holds for this process alone: a child needs an `agentPlaces`."""
import atexit
import os
import shutil
import tempfile

from tools.mapgen import bundle, places

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
TEMP_WORK = tempfile.mkdtemp(prefix='mapgen-test-work-')


def _remove():
    from tools.mapgen.sandbox import _unlock
    _unlock(TEMP_WORK)                     # sandboxes are read-only
    shutil.rmtree(TEMP_WORK, ignore_errors=True)


atexit.register(_remove)
real_work_root = bundle.work_root


def _work_root(repo='.'):
    return TEMP_WORK if os.path.realpath(repo) == REPO else real_work_root(repo)


bundle.work_root = _work_root      # before any module binds the name with `from .bundle import work_root`
places.FOLDER = os.path.join(TEMP_WORK, 'agents')
