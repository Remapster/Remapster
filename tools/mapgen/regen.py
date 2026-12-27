"""`mapgen q regen`: regeneration tickets opened by hand (SPEC 48). Our own code.

    mapgen q regen 9/3 9/4 76 [--why '...'] [--fresh] [--alternates]
    mapgen q regen --all | --type dungeon,city | --event abyssea,dynamis  [--except 222,9/3] [--dry-run]

One ticket for each map; a map with an open one gets a comment there. A change on master needs none of this, since the workflow opens
those (mapqueue.push). This is for what no file of a map says: the scripts, the style or a role's guide changed, a map should be drawn
from nothing, or one that was never drawn should be.

Maps are looked up on origin/master, where the runs start, and all names are checked before anything is written. What is asked for goes
into a marker (mapqueue.asked_note): a ticket that has the same one already gets nothing more, so a command that broke off can be
given again. ticket.py says what the run makes of it.
"""
import argparse
import json
import os

from . import mapqueue as Q
from . import rendered as RD
from . import zonefile as Z

MAIN = 'origin/master'
TOKENS = 'assets/style/tokens.json'


class No(Exception):
    """A name that chooses nothing; the message says what there is."""


class Master:
    """The maps there are on master."""
    def __init__(self, repo='.', at=MAIN):
        self.repo, self.at, self._docs = RD.Repo(repo), at, {}
        self.finished, self.originals = self.repo.finished(at), self.repo.originals(at)
        world = self.repo.doc(at, RD.WORLD)
        self.themes, self.names = RD.themes(world), {}

        def walk(nodes):
            for n in nodes:
                self.names[str(n.get('zone'))] = n.get('name')
                walk(n.get('children', ()))
        for part in ('regions', 'other'):
            walk((world or {}).get(part, ()))

    def doc(self, zone):
        zone = str(zone)
        if zone not in self._docs:
            self._docs[zone] = self.repo.zone(self.at, zone)
        return self._docs[zone]

    def type(self, key):
        """A map's type, as zonefile.style_of has it."""
        zone, mid = key.split('/')
        doc = self.doc(zone) or {'maps': []}
        own = next((m for m in doc['maps'] if str(m['id']) == mid), {})
        kind = own.get('type') or doc.get('type')
        return kind if kind in Z.TYPES else Z.DEFAULT

    def named(self, word, leave_out=False):
        """The maps that a word names: one, or all of a zone. `leave_out`: for --except, where a map that nobody draws does no harm."""
        m = Z.KEY.fullmatch(word)
        if not m:
            raise No(f'{word}: no map or zone. Write 9/3 for a map, 9 for all maps of a zone')
        zone = str(int(m[1]))
        doc = self.doc(zone)
        if doc is None:
            if zone not in self.names:
                raise No(f'{word}: there is no zone {zone}')
            if leave_out:
                return []
            raise No(f'{word}: zone {zone}, {self.names[zone]}, has no zone.json, since the game has no map of it. A run takes a map\'s place and '
                     f'scale from the game\'s record of the map, so there is nothing to run yet. If a new version of the game has one, '
                     f'`mapgen zones {zone}` writes the zone.json; merge that first')
        there = Z.to_draw(doc)
        has = f'Zone {zone} has {Z._list(zone, there) or "no map to draw"}'
        if not m[2]:
            if not there and not leave_out:
                raise No(f'{word}: {has}')
            return [f'{zone}/{x["id"]}' for x in there]
        try:
            _, mid = Z.resolve(word, read=self.doc)
        except Z.NoMap as e:
            raise No(str(e)) from None
        own = next((x for x in doc['maps'] if x['id'] == mid), None)
        if own is None:
            raise No(f'{word}: there is no map {zone}/{mid}. {has}')
        if Z._mark(own) and not leave_out:
            raise No(f'{word}: {zone}/{mid} is not drawn, zone.json says: {Z._mark(own)}. {has}')
        return [f'{zone}/{mid}']


def events(master, repo='.'):
    """{what one may write, in small letters: the theme}, and the themes for a message: those of zones/world.json, with their names in the tokens."""
    try:
        with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
            tokens = json.load(fh)['themes']
    except FileNotFoundError:
        tokens = {}
    names = {t: (tokens.get(t) or {}).get('name') or t for t in sorted(set(master.themes.values()))}
    return {w.lower(): t for t, n in names.items() for w in (t, n)}, \
        ', '.join(t if n.lower() == t else f'{t} ({n})' for t, n in names.items())


def _words(given, flag):
    """The values of a flag, which may stand several times, with commas between them."""
    out = [w.strip() for text in given or () for w in text.split(',') if w.strip()]
    if given and not out:
        raise No(f'{flag}: no value')
    return out


def choose(master, words, every=False, types=None, themes=None, but=None, alternates=False, repo='.'):
    """([maps], [what to say of them]). SystemExit, with everything that is wrong, when a name or value is unknown."""
    wrong = []

    def ask(get, *args):
        try:
            return get(*args)
        except No as e:
            wrong.append(str(e))
            return []
    named = list(dict.fromkeys(k for w in words for k in ask(master.named, w)))
    types, themes, but = ask(_words, types, '--type'), ask(_words, themes, '--event'), ask(_words, but, '--except')
    known, listed = events(master, repo)
    wrong += [f'--type {w}: the types are {", ".join(Z.TYPES)}' for w in types if w.lower() not in Z.TYPES]
    wrong += [f'--event {w}: the events are {listed}' for w in themes if w.lower() not in known]
    # a zone in --except is all of it, also what is not drawn
    out = {k for w in but for k in ask(master.named, w, True)}
    if wrong:
        raise SystemExit('q regen: nothing was opened\n  ' + '\n  '.join(wrong))
    types, themes = {w.lower() for w in types}, {known[w.lower()] for w in themes}
    order = lambda k: (k in master.originals, RD.key_order(k))      # an original's ticket has the lower number
    found = [k for k in sorted(master.finished, key=order) if (every or types or themes) and master.repo.drawn_here(master.at, k)
             and (not types or master.type(k) in types) and (not themes or master.themes.get(k.split('/')[0]) in themes)]
    keys = list(dict.fromkeys([*named, *found]))
    lines = [f'{w} is Remapster\'s map {w.split("_")[1]}: the game\'s map {master.named(w)[0]}' for w in words if '_' in w]
    for of in list(keys):
        theirs = [a for a in sorted(master.originals, key=RD.key_order) if master.originals[a] == of and a not in keys and a not in out]
        more = [a for a in theirs if a in master.finished]
        if alternates:
            keys += more
        elif more and of not in out:
            lines.append(f'{of} has the alternates {", ".join(more)}: left out, --alternates takes them too')
    return [k for k in keys if k not in out], lines


def text(master, key, why, fresh, by, parent=''):
    """(title, body) of the ticket of a map that has none."""
    title, which = Q.head(master.repo, master.at, key)
    new = key not in master.finished
    return title, '\n'.join([
        'This is a new map: it has not been drawn yet.' if new else _wish(fresh), '', *which, '', *_said(why, by), parent.strip(), '',
        '`./mg q next` claims the oldest free tickets and starts their runs.', '', f'<!-- mapgen-queue map={key} -->', Q.asked_note(why, fresh)])


def _wish(fresh):
    return 'This map is to be drawn again from nothing. The feedback stays, and the labels keep their places where they can.' if fresh else \
        'This map is to be generated again. The run goes on from the drawing it has.'


def _said(why, by):
    return [*([f'Reason: {Q.plain(why)}', ''] if why else []), f'Asked for by {Q.plain(by)}.', '']


def _has(texts, why, fresh):
    """The first of these issues or comments with the same request, or None."""
    return next((x for x in texts if {'why': why, 'fresh': bool(fresh)} in Q.told_asked(x.get('body'))), None)


def ask(gh, master, keys, why=None, fresh=False, by='somebody', say=print):
    """Open the tickets, or comment on the open ones. Returns {map: 'opened', 'commented' or 'said before'}."""
    if not gh.dry:
        gh.label(Q.QUEUE)
    have, did = gh.tickets(), {}
    for key in keys:
        issue, held, note = have.get(key), None, ''
        if issue:
            said = gh.comments(issue['number']) if issue.get('comments') else []
            held, before = Q.holder(said), _has([issue, *said], why, fresh)
            did[key] = 'said before' if before else 'commented'
            if not before:
                gh.comment(issue['number'], '\n'.join([_wish(fresh) if key in master.finished else 'This map is still to be drawn.', '',
                                                       *_said(why, by), Q.asked_note(why, fresh)]))
            if held:
                has_it = before is issue or before and before['id'] < held['id']
                note = f'; claimed by {Q.who(held["claim"])}' + (
                    ', whose run has it' if has_it else
                    ': the run under way does not take this in, and its merge closes the ticket. Look then whether it is still needed')
        else:
            of = master.originals.get(key)
            title, body = text(master, key, why, fresh, by, Q.original_md(of, have.get(of)) if of and key in master.finished and not fresh else '')
            issue = have[key] = gh.open(title, body)
            did[key] = 'opened'
        what = {'opened': 'would open', 'commented': 'would comment on'}.get(did[key], did[key]) if gh.dry else did[key]
        kind = ' (new map)' if key not in master.finished else ''
        say(f'{key}{kind}: {what}{f" #{issue["number"]}" if issue["number"] else " a ticket" if gh.dry else ""}{note}')
    return did


def main(argv, gh=None, repo='.'):
    """`mapgen q regen`."""
    p = argparse.ArgumentParser(prog='mapgen q regen', description='Open a regeneration ticket for each of these maps, or comment on its open one. '
                                'The maps named, and those that --all, --type and --event choose, together. No run starts.')
    p.add_argument('maps', nargs='*', metavar='map or zone', help='9/3, or 9 for all maps of the zone; also maps that were never drawn')
    p.add_argument('--why', metavar='TEXT', help='the reason, for the ticket and for the roles of the run')
    p.add_argument('--fresh', action='store_true', help='draw them from nothing (`mapgen fresh`: the feedback and the places of the labels stay); else the run goes on from the drawing')
    p.add_argument('--alternates', action='store_true', help='also the finished alternates of the maps chosen')
    p.add_argument('--all', action='store_true', help='every finished map')
    p.add_argument('--type', action='append', metavar='T,T', help=f'the finished maps of these types: {", ".join(Z.TYPES)}')
    p.add_argument('--event', action='append', metavar='E,E', help='the finished maps with these themes of zones/world.json: abyssea, dynamis, ... With '
                   '--type: those that are both')
    p.add_argument('--except', action='append', dest='but', metavar='M,M', help='never these zones and maps')
    p.add_argument('--dry-run', action='store_true', help='say which maps and how many, and write nothing')
    p.add_argument('--by', metavar='WHO', help='who asks (default: "bot" in local.settings.json, else "editor")')
    a = p.parse_intermixed_args(argv)
    if not (a.maps or a.all or a.type or a.event):
        p.error('name the maps or zones, or choose with --all, --type or --event')
    why = None if a.why is None else Q.one_line(a.why)
    if why == '':
        p.error('--why: there is no reason in it')
    if why and len(why) > Q.WHY_MOST:
        p.error(f'--why: {len(why)} letters, the most is {Q.WHY_MOST}')
    from . import notes as N
    if why and N.leaks(why):
        p.error(f'--why: "{N.leaks(why)[0][1]}": the reason reaches the roles, and none may know of the hand-drawn maps. Say it in another word')
    me = Q._me(a.by, repo)
    from . import startnext
    try:
        startnext._git(repo, 'fetch', '-q', 'origin')
    except startnext.Cannot as e:
        raise SystemExit(f'q regen: {e}; nothing was opened') from None
    master = Master(repo)
    keys, lines = choose(master, a.maps, a.all, a.type, a.event, a.but, a.alternates, repo)
    say = lambda text: print(text, flush=True)
    for line in lines:
        say(line)
    if not keys:
        say('no map is chosen')
        return 1
    gh, did = gh or Q.GitHub(), []
    gh.dry = gh.dry or a.dry_run

    def told(text):
        did.append(text)
        say(text)
    try:
        got = ask(gh, master, keys, why, a.fresh, Q.who(me), told)
    except Q.GhError as e:
        raise SystemExit(f'q regen: GitHub did not answer as it should: {e}\n{len(did)} of {len(keys)} maps are done. The same command again goes on '
                         'with the rest: a ticket that says this already gets nothing more') from None
    finally:
        Q.mute(gh, repo, say)                     # also those of a command that broke off
    n = lambda what: sum(v == what for v in got.values())
    new = sum(k not in master.finished for k in keys)
    several = lambda k, word: f'{k} {word}{"s" * (k != 1)}'
    say(several(len(keys), 'map') + (f', {new} of them never drawn' if new else '') + f': {several(n("opened"), "ticket")} {"to open" if a.dry_run else "opened"}, '
        f'{several(n("commented"), "comment")}, {n("said before")} said before' + ('. Nothing was written' if a.dry_run else ''))
    return 0
