"""The database and the files as they came, in one folder outside git; and the fetching of new ones from GitHub."""
import hashlib
import json
import os
import re
import sqlite3
import subprocess

from . import rcap

REPO = 'Remapster/remapster_capture'
LABEL = 'data'
TERMS = re.compile(r'^- \[[xX]\] I agree to these terms, and I recorded this data myself on a retail server\.\s*$', re.M)
LINK = re.compile(r'https://github\.com/user-attachments/files/\d+/[A-Za-z0-9._-]+')
MAX_LINKS = 10                 # of an issue

SCHEMA = '''
create table if not exists file(
    id integer primary key, run integer not null, issue integer not null, url text not null, hash text,
    account_id integer not null, account text not null, sent text not null,
    refused text,                                       -- why the whole file was not taken
    unique(issue, url));
create table if not exists left_out(file integer not null references file, why text not null, lines integer not null);
create table if not exists position(
    file integer not null references file, kind text, zone integer, id integer, name text, x real, y real, z real,
    map integer, model integer, time text);
'''


class Store:
    def __init__(self, folder):
        os.makedirs(os.path.join(folder, 'files'), exist_ok=True)
        self.folder = folder
        self.db = sqlite3.connect(os.path.join(folder, 'captures.sqlite'))
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)

    def rows(self, sql, *args):
        return self.db.execute(sql, args).fetchall()

    def last_run(self):
        return self.rows('select coalesce(max(run), 0) from file')[0][0]

    def add(self, data, run, issue, url, account_id, account, sent):
        """Take one file. Returns why it was refused, or None."""
        digest = hashlib.sha256(data).hexdigest() if len(data) <= rcap.MAX_BYTES else None     # a cut download has no hash
        twin = self.rows('select issue from file where hash = ? order by id', digest)
        why, records, left_out = None, [], {}
        try:
            if twin:
                raise rcap.Refused(f'the same file as in issue {twin[0]["issue"]}')
            for text in rcap.unpack(data):
                found, left = rcap.parse(text)
                records += found
                left_out = left + rcap.Counter(left_out)
        except rcap.Refused as e:
            why, records, left_out = str(e), [], {}
        if digest and not twin:
            with open(os.path.join(self.folder, 'files', digest), 'wb') as fh:
                fh.write(data)
        with self.db:
            n = self.db.execute('insert into file(run, issue, url, hash, account_id, account, sent, refused) values(?,?,?,?,?,?,?,?)',
                                (run, issue, url, digest, account_id, account, sent, why)).lastrowid
            self.db.executemany('insert into left_out values(?,?,?)', [(n, k, v) for k, v in left_out.items()])
            self.db.executemany(f'insert into position values({",".join("?" * 11)})', [(n, *r) for r in records])
        return why


def gh_issues():
    """All issues with the label, open and closed."""
    p = subprocess.run(['gh', 'api', '--method', 'GET', '--paginate', '--slurp',
                        f'repos/{REPO}/issues?labels={LABEL}&state=all&per_page=100'], capture_output=True)
    if p.returncode:
        raise SystemExit(f'gh could not list the issues: {p.stderr.decode(errors="replace").strip()}')
    return [i for page in json.loads(p.stdout) for i in page if 'pull_request' not in i]


def gh_download(url):
    """At most one byte more than a file may have, or None when GitHub does not give it."""
    with subprocess.Popen(['gh', 'api', '--method', 'GET', url], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as p:
        data = p.stdout.read(rcap.MAX_BYTES + 1)
        if len(data) > rcap.MAX_BYTES:
            p.kill()
            return data
    return None if p.returncode else data


def agreed(body):
    """Is the box under the last heading "Terms" ticked? An earlier one can be in the player's own words."""
    return bool(TERMS.search(body.replace('\r', '').rpartition('### Terms\n')[2]))


def fetch(store, issues=gh_issues, download=gh_download):
    """Take what is new. Reads from GitHub and writes nothing there. Yields a line on each file, for the person who runs it."""
    run = store.last_run() + 1
    for i in sorted(issues(), key=lambda i: i['number']):
        n, body, user = i['number'], i['body'] or '', i['user']
        if not user or not agreed(body):
            yield f'issue {n}: passed over, ' + ('the terms are not ticked' if user else 'it has no account any more')
            continue
        links = list(dict.fromkeys(LINK.findall(body)))
        if not links:
            yield f'issue {n}: no file in it'
        if len(links) > MAX_LINKS:
            yield f'issue {n}: {len(links)} files, only the first {MAX_LINKS} are taken'
        for url in links[:MAX_LINKS]:
            if store.rows('select 1 from file where issue = ? and url = ?', n, url):
                continue
            data = download(url)
            if data is None:
                yield f'issue {n}: GitHub does not give {url}, the next run tries again'
                continue
            why = store.add(data, run, n, url, user['id'], user['login'], i['created_at'])
            yield f'issue {n}, {user["login"]}: ' + (f'refused, {why}' if why else 'taken')
