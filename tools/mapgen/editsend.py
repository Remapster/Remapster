"""Send saved maps as one pull request from the map editor (docs/mapgen/EDITOR.md, "Sending"). Our own code, no HTTP server in it.

    sendable(repo, maps)                -> [{map, state, sent}] of the maps that somebody changed here
    account(repo, login)                -> {login, id}: the GitHub account whose name the commit gets; kept in build/edit/github.json
    send(repo, maps, keys, who, busy)   -> {url, branch, maps}: the branch is on GitHub, and `url` is its page for a new pull request

**The checkout is not touched**: no branch, no index, no file. The files are put into a tree with an index of its own, on top of the newest
master, and that one commit is pushed under a new name. Until the push nobody sees anything of it, and a push is there or it is not.

**The name of the branch is made of what is sent**, so the same maps sent twice, or again after a lost connection, are one branch.

**What goes along** of a map: the files that the editor and compose write (`names_of`), and of the zone's markers.json only the places of its own
markers. A map is refused when it is not composed, when an agent's file of it is changed here too, and when it has changed on master
since this checkout's copy. What was sent from here is no such change, so that a map can be changed on and sent again after its merge.

**Who**: the name and address of the commit are the login and GitHub's no-reply address, and git's own settings are neither used nor changed. No password
or token is read here: git signs in by itself, and the address of an account is public.
"""
import hashlib
import json
import os
import re
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

from . import alternate, editdoc, editmarkers, editwork, rendered
from .bundle import Bundle
from .imgio import atomic_write

ACCOUNT, SENT = 'github.json', 'sent.json'          # in build/edit
LABEL = 'mapgen-pr'                         # mapqueue.PR
MASTER = 'refs/remotes/origin/master'
API = 'https://api.github.com/users/'
LOGIN = re.compile(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?')
GITHUB = re.compile(r'(?:https://(?:[^/@]*@)?|ssh://git@|git@)github\.com[/:]([\w.-]+/[\w.-]+?)(?:\.git)?/?')
LONGEST = 1900                              # letters of the address: Windows opens none over about 2000
WAIT = 600                                  # seconds for a fetch or a push: somebody may have to sign in meanwhile
LOCK = threading.Lock()                     # one at a time


class Cannot(Exception):
    """Nothing was sent, and why: sentences for a person."""


# ---- git --------------------------------------------------------------------------------------------------------------------

OFFLINE = re.compile(r'could not resolve|failed to connect|could not connect|connection (?:was |timed |refused|reset|closed)|timed out|too slow|network is|'
                     r'unable to connect|hung up|early EOF|SSL|returned error: 5', re.I)
NO_ENTRY = re.compile(r'authentication failed|could not read (?:username|password)|permission (?:to|denied)|returned error: 40[13]|repository not found|'
                      r'access denied|write access|terminal prompts disabled|cancel', re.I)


def _git(repo, *args, data=None, env=None, check=True, wait=None):
    """What git prints, None when it fails and `check` is off."""
    try:
        p = subprocess.run(['git', '--no-optional-locks', '-C', repo, *args], capture_output=True, timeout=wait,
                           env={**os.environ, 'LC_ALL': 'C', 'GIT_TERMINAL_PROMPT': '0', **(env or {})}, **({'input': data} if data is not None else {'stdin': subprocess.DEVNULL}))
    except FileNotFoundError:
        raise Cannot('Git is not installed, or this window does not find it. Install it (step 1 of the setup), then start the editor again.') from None
    except subprocess.TimeoutExpired:
        raise Cannot('GitHub did not answer in time. Try again: what arrived is found again.') from None
    if p.returncode and check:
        raise Cannot(_why(args, p.stderr.decode('utf-8', 'replace')))
    return None if p.returncode else p.stdout.decode('utf-8', 'surrogateescape')


def _why(args, text):
    """What a person can do about an error of git. An address in it may have a password, which nobody needs to see."""
    if NO_ENTRY.search(text):
        return 'GitHub did not let git in. Type git push --dry-run in this folder, in PowerShell or a terminal, and sign in there with an account that can write to this repository. Then send again.'
    if OFFLINE.search(text):
        return 'GitHub cannot be reached. Look at your connection and try again: nothing is half done.'
    lines = [x.strip() for x in re.sub(r'://[^/@\s]*@', '://', text).splitlines() if x.strip()]
    return f'git {next(a for a in args if a[0] != "-" and "=" not in a)} did not work: ' + (' '.join(lines[-3:]) or 'it gave no reason.')


NET = '-c', 'http.lowSpeedLimit=1', '-c', 'http.lowSpeedTime=120'       # a connection that is dead, not one that is slow


def _project(repo):
    """Owner and name of the repository on GitHub."""
    if _git(repo, 'rev-parse', '--git-dir', check=False) is None:
        raise Cannot('This folder is no copy that git knows. Get the maps with git clone (step 3 of the setup).')
    m = GITHUB.fullmatch((_git(repo, 'config', '--get', 'remote.origin.url', check=False) or '').strip())
    if not m:
        raise Cannot('This copy does not come from GitHub: its remote "origin" is missing or another place.')
    return m[1]


def _tree(repo, at, folder):
    """{path: blob} below a folder at a commit."""
    rows = _git(repo, 'ls-tree', '-r', '-z', at, '--', folder).split('\0')
    return {path: about.split()[2] for about, path in (r.split('\t', 1) for r in rows if r)}


def _hash(repo, paths, *write):
    """{path: its blob, None where there is no file}. With '-w' the blobs are in git then: not before a map can go, since editwork takes what git has for sent."""
    there = [p for p in paths if os.path.isfile(os.path.join(repo, p))]
    got = _git(repo, 'hash-object', *write, '--stdin-paths', data=''.join(p + '\n' for p in there).encode()).split() if there else []
    return {**dict.fromkeys(paths), **dict(zip(there, got, strict=True))}


# ---- the maps ---------------------------------------------------------------------------------------------------------------

def names_of(bundle):
    """The files in a map's folder that the editor and compose write. An alternate's shapes are in git as its patch."""
    own = {n for part in editdoc.PARTS for n in part.files} - {editmarkers.FILE} | {'map.svg', rendered.PICTURE, 'ornaments.json'}
    return sorted(own - {'decor.svg'} | {alternate.PATCH} if os.path.exists(os.path.join(bundle.zone, alternate.PATCH)) else own)


def _read(repo, name):
    try:
        got = json.loads(editdoc.data_of(editdoc.folder(repo, name)) or b'{}')
    except ValueError:
        got = {}
    return got if isinstance(got, dict) else {}


def _sign(bundle):
    """What a map is now, to see whether it was sent like this."""
    now = {n: editwork.blob(os.path.join(bundle.zone, n)) for n in names_of(bundle)}
    own = editmarkers.own(bundle, editdoc.data_of(editmarkers.path(bundle)))
    return hashlib.sha256(json.dumps([now, own and own.decode()], sort_keys=True).encode()).hexdigest()


def sendable(repo, maps, changed, busy=()):
    """[{map, state, sent}], in the order of `maps`. `changed`: as edit.changed lists it. `state`: 'ready', 'saved' (compose is missing) or 'busy' (it is being
    composed). `sent`: {url, same} when this map was sent before, `same` when nothing was changed since."""
    rows, notes, out = {c['map']: c['files'] for c in changed}, _read(repo, SENT), []
    moved = {z: _git(repo, 'cat-file', 'blob', f'HEAD:zones/{z}/{editmarkers.FILE}', check=False) for z, files in rows.items() if '/' not in z and editmarkers.FILE in files}
    late = editwork.uncomposed(repo, changed)
    for key in (m['map'] for m in maps):
        b, was = Bundle(key, repo), moved.get(key.split('/')[0])
        if not set(rows.get(key, ())) & {*names_of(b)} and (was is None or editmarkers.own(b, was.encode()) == editmarkers.own(b, editdoc.data_of(editmarkers.path(b)))):
            continue
        note = notes.get(key)
        out.append({'map': key, 'state': 'busy' if key in busy else 'saved' if key in late else 'ready',
                    'sent': note and {'url': note['url'], 'same': note['sign'] == _sign(b)}})
    return out


def _title(m):
    line = re.match(r'Map (#\d+)', m['line'] or '')
    return f'{m["name"]}{f" {line[1]}" if line else ""} ({m["map"]})'


def _files(repo, bundle, base, master, name, sent):
    """{path: blob} of what a map has that master has not. `sent`: {path: [blobs that went from here before]}. Raises Cannot for a map that cannot go."""
    folder = f'zones/{bundle.map}/'
    was, there = _tree(repo, base, folder), _tree(repo, master, folder)
    mine = _hash(repo, [folder + n for n in names_of(bundle)])
    if [p for p in was.keys() | there.keys() if there.get(p) != was.get(p) and (p not in mine or there.get(p) not in (mine[p], *sent.get(p, ())))]:
        raise Cannot(f'{name} was changed on GitHub since your copy of it. Yours would put the old files back. Get the newest maps first (git pull).')
    here = {p for p in _git(repo, 'diff', '--name-only', '--no-renames', '-z', base, '--', folder).split('\0') if p}
    other = sorted(p[len(folder):] for p in here - mine.keys() if rendered.is_input(p))
    if other:
        raise Cannot(f'{name} has a change that is not from the editor: {", ".join(other)}. Send this map with git.')
    return {p: b for p, b in mine.items() if b != there.get(p)}


def _markers(repo, bundles, base, master, titles, notes):
    """({path: text}, {map: what `editmarkers.carried` gave}) of the markers.json files: master's, with the moved markers of these maps."""
    old, new, now, moved = {}, {}, {}, {}

    def zone(z):
        path = f'zones/{z}/{editmarkers.FILE}'
        if z not in now:
            now[z] = (editdoc.data_of(os.path.join(repo, path)) or b'').replace(b'\r\n', b'\n').decode('utf-8')
            old[z], new[z] = (_git(repo, 'cat-file', 'blob', f'{at}:{path}', check=False) or '' for at in (base, master))
        return z
    for b in bundles:
        z = zone(b.map.split('/')[0])
        if now[z] == old[z]:
            continue
        moved[b.map] = editmarkers.carried(b, old[z], now[z])
        for key, ids in moved[b.map].items():
            to, number = key.split('/')
            text = editmarkers.put(old[zone(to)], new[to], int(number), ids, notes.get(b.map, {}).get('places', {}).get(key, {}))
            if text is None:
                raise Cannot(f'The markers of {titles[b.map]} were changed on GitHub since your copy of them. Get the newest maps first (git pull).')
            new[to] = text
    return {f'zones/{z}/{editmarkers.FILE}': t for z, t in new.items() if t != (_git(repo, 'cat-file', 'blob', f'{master}:zones/{z}/{editmarkers.FILE}', check=False) or '')}, moved


# ---- who --------------------------------------------------------------------------------------------------------------------

def known(repo):
    """The account that was given before, or None."""
    got = _read(repo, ACCOUNT)
    return got if LOGIN.fullmatch(str(got.get('login'))) and type(got.get('id')) is int else None


def account(repo, login):
    """Ask GitHub for the account of a login, and keep it."""
    login = str(login or '').strip().lstrip('@')
    if not LOGIN.fullmatch(login):
        raise Cannot('That is no GitHub name. It is the one in the address of your page: github.com/<name>.')
    was = known(repo)
    if was and was['login'].lower() == login.lower():
        return was
    try:
        with urllib.request.urlopen(urllib.request.Request(API + login, headers={'User-Agent': 'map-editor', 'Accept': 'application/vnd.github+json'}), timeout=20) as r:
            got = json.load(r)
        out = {'login': got['login'], 'id': got['id']}
        if got.get('type') != 'User' or not LOGIN.fullmatch(out['login']) or type(out['id']) is not int:
            raise Cannot(f'{login} is no account of a person on GitHub.')
    except urllib.error.HTTPError as e:
        raise Cannot(f'GitHub knows no account {login}.' if e.code == 404 else 'GitHub does not say now whose account that is. Try again later: nothing was sent.') from None
    except (OSError, ValueError, KeyError, TypeError):
        raise Cannot('GitHub cannot be reached to look up your no-reply address. Nothing was sent.') from None
    atomic_write(editdoc.folder(repo, ACCOUNT), json.dumps(out))
    return out


# ---- sending ----------------------------------------------------------------------------------------------------------------

def _page(project, branch, title, names):
    """GitHub's page for a new pull request, filled in. A long list of maps is cut: the title and the commit count them all."""
    for n in range(len(names), -1, -1):
        more = f'\n- and {len(names) - n} more' if n < len(names) else ''
        body = 'Changed by hand in the map editor:\n\n' + '\n'.join(f'- {x}' for x in names[:n]) + more
        url = f'https://github.com/{project}/compare/master...{branch}?' + urllib.parse.urlencode(
            {'expand': 1, 'title': title, 'body': body, 'labels': LABEL}, quote_via=urllib.parse.quote)
        if len(url) <= LONGEST:
            break
    return url


def _commit(repo, master, files, who, text):
    """A commit on top of master with these files, by an index of its own."""
    address = f'{who["id"]}+{who["login"]}@users.noreply.github.com'
    with tempfile.TemporaryDirectory(prefix='map-editor-') as d:
        env = {'GIT_INDEX_FILE': os.path.join(d, 'index')}
        _git(repo, 'read-tree', master, env=env)
        rows = ''.join(f'100644 {b}\t{p}\0' if b else f'0 {"0" * 40}\t{p}\0' for p, b in files.items())
        _git(repo, 'update-index', '-z', '--index-info', data=rows.encode(), env=env)
        tree = _git(repo, 'write-tree', '--missing-ok', env=env).strip()          # a clone without all blobs need not fetch them for this
    env = {f'GIT_{k}_{n}': v for k in ('AUTHOR', 'COMMITTER') for n, v in (('NAME', who['login']), ('EMAIL', address), ('DATE', f'{int(time.time())} +0000'))}
    return _git(repo, 'commit-tree', tree, '-p', master, data=text.encode('utf-8'), env=env).strip()


def send(repo, maps, changed, keys, who, busy=set):
    """Put these maps on a new branch on GitHub. `maps`: as editdoc.maps lists them; `changed`, `busy`: functions, what `sendable` takes."""
    with LOCK:
        project, rows = _project(repo), [m for m in maps if m['map'] in keys]
        if not rows or len(rows) != len(set(keys)):
            raise Cannot('Choose at least one map.' if not keys else 'One of these maps is not in this copy any more.')
        titles, bundles = {m['map']: _title(m) for m in rows}, [Bundle(m['map'], repo) for m in rows]
        signs = {b.map: _sign(b) for b in bundles}
        _git(repo, *NET, 'fetch', '--quiet', '--no-tags', '--no-recurse-submodules', 'origin', f'+refs/heads/master:{MASTER}', wait=WAIT)
        master = _git(repo, 'rev-parse', '--verify', f'{MASTER}^{{commit}}').strip()
        base = (_git(repo, 'merge-base', 'HEAD', master, check=False) or '').strip()
        if not base:
            raise Cannot('This copy has nothing in common with the maps on GitHub. Make a new one (step 3 of the setup).')
        notes, files, texts, moved, wrong = _read(repo, SENT), {}, {}, {}, []
        try:
            texts, moved = _markers(repo, bundles, base, master, titles, notes)
        except Cannot as e:
            wrong = [str(e)]
        for b in bundles:
            try:
                own = _files(repo, b, base, master, titles[b.map], notes.get(b.map, {}).get('files', {}))
                if not own and not wrong and not any(f'zones/{k.split("/")[0]}/{editmarkers.FILE}' in texts for k in moved.get(b.map, ())):
                    wrong.append(f'{titles[b.map]} is on GitHub already, just as you have it.')
                files |= own
            except Cannot as e:
                wrong.append(str(e))
        now = {r['map']: r['state'] for r in sendable(repo, rows, changed(), busy())}         # after the files were read: a save since then shows here
        wrong += [f'{titles[k]} is being composed. Wait until that is done.' if now.get(k) == 'busy' else f'{titles[k]} is saved but not composed. Compose it first.'
                  for k in titles if now.get(k) in ('busy', 'saved')]
        wrong += [f'{titles[b.map]} was changed at this moment. Try again.' for b in bundles if now.get(b.map) == 'ready' and _sign(b) != signs[b.map]]
        if wrong:
            raise Cannot('\n'.join(dict.fromkeys(wrong)))
        if _hash(repo, files, '-w') != files:
            raise Cannot('One of these maps was changed at this moment. Try again.')
        files |= {p: _git(repo, 'hash-object', '-w', '--stdin', data=t.encode('utf-8')).strip() for p, t in texts.items()}
        names = list(titles.values())
        title = f'{names[0]} changed by hand' if len(names) == 1 else f'{len(names)} maps changed by hand: {", ".join(m["name"] for m in rows[:3])}{" ..." if len(rows) > 3 else ""}'
        what = hashlib.sha256(json.dumps([who['login'], sorted(files.items())]).encode()).hexdigest()[:10]
        branch = f'by-hand-{rows[0]["map"].replace("/", "-") if len(rows) == 1 else f"{len(rows)}-maps"}-{what}'
        ref = f'refs/heads/{branch}'
        if not _git(repo, *NET, 'ls-remote', 'origin', ref, wait=WAIT).strip():
            commit = _commit(repo, master, files, who, '\n'.join([title, '', 'In the map editor:', *(f'- {n}' for n in names), '']))
            _git(repo, *NET, 'push', '--quiet', f'--force-with-lease={ref}:', 'origin', f'{commit}:{ref}', wait=WAIT)      # never onto a branch that is there
        url = _page(project, branch, title, names)
        for k, s in signs.items():
            note = notes[k] = {'files': {}, 'places': {}, **notes.get(k, {}), 'url': url, 'sign': s}
            for p, b in files.items():
                if p.startswith(f'zones/{k}/'):
                    note['files'].setdefault(p, []).append(b)
            for key, ids in moved.get(k, {}).items():
                for i, at in ids.items():
                    note['places'].setdefault(key, {}).setdefault(i, []).append(at)
        atomic_write(editdoc.folder(repo, SENT), json.dumps(notes))
        return {'url': url, 'branch': branch, 'maps': list(titles)}
