"""Usage limits of the claude account (Akaden, 2026-12-21; SPEC 29): what a session said about one, and how long runs wait
for it. Our own code.

**What claude gives** (2.1.354, seen by running it against a stand-in API that refuses as the real one does). `claude -p`
exits with 1; its JSON has `api_error: usage_limit_reached`, `api_error_status: 429` and as `result` "You've hit your
5-hour limit · resets 1:21am (America/Chicago)", or "weekly limit · resets Dec 24, 6:55am (...)", "Opus limit", "You're out
of usage credits · resets ...", without the reset when the API named none. The time there is cut to the minute. The
session's transcript has the same message with `quotaLimits`: `resetsAt` in seconds and `rateLimitType` (five_hour,
seven_day, seven_day_opus, overage), and `apiErrorParams.limit_model` for the limit of one model. A 429 that is no usage
limit says "(not your usage limit)" and has no api_error.

**What is kept**: the file `limits` in the folder of the places (places.py), read and written under its lock: one entry per
account, kind and model. Runs of that account (and model) wait until MARGIN after the reset. Without a time they wait STEPS,
longer each time; then one session tries, and the others go once it has worked for PROBE seconds. An entry goes when its
time is over, or when a session that started after it completes. The account is a hash of its ids, never the ids.
"""
import calendar
import datetime
import functools
import hashlib
import json
import os
import re
import time
import zoneinfo

from . import osys
from .imgio import atomic_write

FILE = 'limits'
MARGIN = 60                                 # seconds after the reset before a session starts
SOON = 180                                  # seconds between a session that met a limit and the next, at least
STEPS = (300, 600, 1200, 2400, 3600)        # seconds to wait when no reset time is given; the last again and again
PROBE = 120                                 # seconds the first session after such a wait works before the others start
REACHED = 'usage_limit_reached'
HIT = re.compile(r"hit your [^.·]{0,40}limit|out of (?:extra usage|usage credits)|usage limit reached", re.I)
RESETS = re.compile(r'resets (?:(?P<mon>[A-Z][a-z]{2}) (?P<day>\d+)(?:, (?P<year>\d{4}))?,? )?(?:at )?(?P<h>\d+)'
                    r'(?::(?P<m>\d\d))? ?(?P<half>[ap]m)(?: \((?P<zone>[^)]+)\))?')


# ---- what a session said ------------------------------------------------------------------------------------------------

def reset_in(text, now=None):
    """The reset time in claude's text, in seconds, or None. It is cut to the minute there: the end of that minute."""
    m = RESETS.search(text or '')
    if not m:
        return None
    now = now or time.time()
    try:
        zone = zoneinfo.ZoneInfo(m['zone']) if m['zone'] else None
        here = datetime.datetime.fromtimestamp(now, zone)
        at = here.replace(hour=int(m['h']) % 12 + 12 * (m['half'] == 'pm'), minute=int(m['m'] or 0), second=0, microsecond=0)
        if m['mon']:
            at = at.replace(year=int(m['year'] or here.year), month=list(calendar.month_abbr).index(m['mon']), day=int(m['day']))
            if not m['year'] and at.timestamp() < now - 86400:           # said in December of January
                at = at.replace(year=at.year + 1)
        elif at.timestamp() < now - 120:
            at += datetime.timedelta(days=1)
        return at.timestamp() + 60
    except (ValueError, KeyError, zoneinfo.ZoneInfoNotFoundError):
        return None


def _in_transcript(path, since):
    """The transcript's last message on a usage limit since the time `since`, {} without one."""
    out = {}
    try:
        with open(path, encoding='utf-8', errors='replace') as fh:
            for line in fh:
                if REACHED not in line:
                    continue
                x = json.loads(line)
                if x.get('isApiErrorMessage') and x.get('apiError') == REACHED and \
                        datetime.datetime.fromisoformat(x['timestamp']).timestamp() >= since - 5:
                    out = x
    except (OSError, TypeError, ValueError, KeyError, AttributeError):
        pass
    return out


def found(got, said='', log=None, since=0.0):
    """{kind, model, reset} of the usage limit a failed session ended on, or None when that was something else. `got`: its
    JSON result; `said`: its words; `log`: its transcript; `since`: when it started."""
    if got.get('api_error') != REACHED and (not HIT.search(said) or 'not your usage limit' in said):
        return None
    x = _in_transcript(log, since) if log else {}
    quota, params = x.get('quotaLimits') or {}, x.get('apiErrorParams') or {}
    kind = re.search(r'hit your (.{1,40}?) limit', said)
    kind = kind[1] if kind else 'usage credits' if 'credits' in said else quota.get('rateLimitType') or 'usage'
    model = params.get('limit_model') or next((m for m in ('Opus', 'Sonnet', 'Haiku', 'Fable') if kind.startswith(m)), None)
    reset = quota.get('resetsAt')
    if isinstance(reset, bool) or not isinstance(reset, (int, float)):
        reset = reset_in(said)
    return {'kind': kind, 'model': model, 'reset': reset}


# ---- the account --------------------------------------------------------------------------------------------------------

@functools.lru_cache(maxsize=4)
def _ids(path, mtime):
    with open(path, encoding='utf-8') as fh:
        x = json.load(fh).get('oauthAccount') or {}
    return f'{x["accountUuid"]} {x.get("organizationUuid")}'


def account():
    """A short hash that tells the account claude works with here from others."""
    ids = os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('CLAUDE_CODE_OAUTH_TOKEN')
    if not ids:
        home = os.environ.get('CLAUDE_CONFIG_DIR')
        path = os.path.join(home or os.path.expanduser('~'), '.claude.json')
        try:
            ids = _ids(path, os.path.getmtime(path))
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            ids = path
    return hashlib.sha256(ids.encode()).hexdigest()[:12]


# ---- the entries ----------------------------------------------------------------------------------------------------------

def load(top):
    try:
        with osys.reading(os.path.join(top, FILE)) as fh:
            return [x for x in json.load(fh) if isinstance(x, dict) and 'until' in x]
    except (OSError, ValueError, TypeError):
        return []


def save(top, entries):
    now = time.time()
    atomic_write(os.path.join(top, FILE), json.dumps([x for x in entries if x['until'] > now - 86400 and not _over(x, now)]))


def _over(x, now):
    if x['reset']:
        return now >= x['until']
    return bool(x.get('probe')) and now >= x['probe'] + PROBE


def _holds(x, now):
    return now < x['until'] or not x['reset'] and bool(x.get('probe')) and now < x['probe'] + PROBE


def _about(x, who, model):
    return x['account'] == who and (not x['model'] or not model or x['model'].split()[0].lower() in model.lower())


def active(entries, who, model=None, now=None):
    """The entry that holds up a session of the account and model the longest, or None."""
    now = now or time.time()
    return max((x for x in entries if _about(x, who, model) and _holds(x, now)), key=lambda x: x['until'], default=None)


def add(entries, who, hit, now=None):
    """`entries` with the limit `hit` (found's), and its entry."""
    now = now or time.time()
    key = lambda x: (x['account'], x['kind'], x['model'])
    new = {'account': who, 'kind': hit['kind'], 'model': hit['model'], 'reset': hit['reset'], 'at': now, 'tries': 1}
    old = next((x for x in entries if key(x) == key(new)), None)
    if new['reset']:
        new['until'] = max(new['reset'] + MARGIN, now + SOON)
    elif old and now < old['until']:              # several sessions met it at once
        return entries, old
    else:
        new['tries'] = old['tries'] + 1 if old and not old['reset'] else 1
        new['until'] = now + STEPS[min(new['tries'], len(STEPS)) - 1]
    return [x for x in entries if x is not old] + [new], new


def untried(entries, who, model):
    """The entries without a reset time that no session has tried since the last wait."""
    return [x for x in entries if not x['reset'] and _about(x, who, model) and not x.get('probe')]


def probed(entries, who, model, now=None):
    """`entries` once a session of the account starts: it is the one that tries, where no reset time was given."""
    tried = untried(entries, who, model)
    return [{**x, 'probe': now or time.time()} if x in tried else x for x in entries]


def without(entries, who, model, since):
    """`entries` after a session that started at `since` completed: the limits known before it are over."""
    return [x for x in entries if not (_about(x, who, model) and x['at'] < since)]


def when(t, now=None):
    now = now or time.time()
    at, left = time.localtime(t), t - now
    text = f'at {time.strftime("%H:%M", at)}'
    if at[:3] != time.localtime(now)[:3]:
        text = f'{time.strftime("%a %d %b", at)} {text}'
    return text + (f', in {left // 86400:.0f} d {left % 86400 // 3600:.0f} h' if left > 86400 else '')


def text(x):
    """'usage limit (weekly), goes on Thu 24 Dec at 06:56, in 2 d 7 h' of an entry."""
    if x['reset']:
        return f'usage limit ({x["kind"]}), goes on {when(x["until"])}'
    if time.time() >= x['until']:
        return f'usage limit ({x["kind"]}, no reset time given), one session tries whether it is over'
    return f'usage limit ({x["kind"]}, no reset time given), tries again {when(x["until"])}'
