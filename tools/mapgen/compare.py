"""The comparison picture of a pull request that generates a map again (SPEC 48): the map's picture on master above, the new one below.

Both are renders/map.webp, at the base commit and now, at the same scale and with their places in line. The picture is in no
commit's final tree: one commit of the branch adds renders/compare.webp and the next one takes it out again, and the
pull request's text links to the first (prtext.py). git keeps that commit with the branch's history, so the link holds after the merge.
"""
import io
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

from . import picture

FILE = 'renders/compare.webp'               # in the map's folder, in that one commit
CAPTIONS = 'Before', 'After'
STRIP, SIZE = 112, 72                       # px: the height of a caption's strip, and of its letters
PAPER, INK = (255, 255, 255), (32, 32, 32)


def _git(bundle, *args, data=None, env=None, check=True):
    p = subprocess.run(['git', '-C', bundle.zone, *args], capture_output=True, env=env,
                       **({'stdin': subprocess.DEVNULL} if data is None else {'input': data}))
    if p.returncode and check:
        raise RuntimeError(f'git {args[0]}: {p.stderr.decode("utf-8", "replace").strip()}')
    return None if p.returncode else p.stdout


def _at(bundle, commit, name):
    return _git(bundle, 'cat-file', 'blob', f'{commit}:./{name}', check=False) if commit else None


def side(webp, svg):
    """(picture, its box in map units): one of before the letters of the grid shows only a part of the map. What is outside a torn
    edge gets the colour of the ground."""
    with Image.open(io.BytesIO(webp)) as im:
        seen = im.convert('RGBA')
    img = Image.new('RGB', seen.size, PAPER)
    img.paste(seen, mask=seen.getchannel('A'))
    return img, picture.drawing_box(svg) if svg else (0, 0, 512, 512)


def draw(before, after):
    """The two (picture, box) one above the other, at the scale of the new one."""
    k = after[0].width / (after[1][2] - after[1][0])
    left = min(before[1][0], after[1][0])
    sized = []
    for img, box in (before, after):
        size = round((box[2] - box[0]) * k), round((box[3] - box[1]) * k)
        sized.append((img if img.size == size else img.resize(size, Image.LANCZOS), round((box[0] - left) * k)))
    out = Image.new('RGB', (max(x + img.width for img, x in sized), sum(img.height + STRIP for img, _ in sized)), PAPER)
    pen, font, y = ImageDraw.Draw(out), ImageFont.load_default(SIZE), 0
    for (img, x), said in zip(sized, CAPTIONS):
        pen.text((out.width / 2, y + STRIP / 2), said, INK, font, 'mm')
        out.paste(img, (x, y + STRIP))
        y += STRIP + img.height
    return out


def make(bundle, base, repo='.'):
    """Put the comparison into the branch's history. Returns {commit, old, new} (the blobs of the two pictures), or None for a map
    that had no picture at `base` or has the same one still. The checkout's files and what is staged stay as they are."""
    from . import advance as A
    blob = lambda c: (_git(bundle, 'rev-parse', '-q', '--verify', f'{c}:./{picture.FILE}', check=False) or b'').decode().strip()
    old, new = blob(base) if base else '', blob('HEAD')
    if not old or not new or old == new:
        return None
    img = draw(*(side(_at(bundle, c, picture.FILE), _at(bundle, c, 'map.svg')) for c in (base, 'HEAD')))
    data = io.BytesIO()
    img.save(data, 'WEBP', quality=picture.QUALITY, method=6)
    path = os.path.relpath(os.path.join(bundle.zone, *FILE.split('/')), repo).replace(os.sep, '/')
    with A._committing(repo), tempfile.TemporaryDirectory() as tmp:
        said, env = A.as_editor(repo, f'Map generation: {bundle.map} before and after, for the pull request')
        gone, _ = A.as_editor(repo, f'Map generation: {bundle.map} before and after taken out again; the pull request shows it from the commit before')
        env['GIT_INDEX_FILE'] = os.path.join(tmp, 'index')
        git = lambda *args, **kw: _git(bundle, *args, env=env, **kw).decode().strip()
        head = git('rev-parse', 'HEAD')
        git('read-tree', head)
        git('update-index', '--add', '--cacheinfo', f'100644,{git("hash-object", "-w", "--stdin", data=data.getvalue())},{path}')
        with_it = git('commit-tree', git('write-tree'), '-p', head, '-m', said)
        without = git('commit-tree', f'{head}^{{tree}}', '-p', with_it, '-m', gone)
        git('update-ref', '-m', 'mapgen: before and after', 'HEAD', without, head)
    return {'commit': with_it, 'old': old, 'new': new}
