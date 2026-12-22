"""What a trim may say about how a layer's walls are traced: its optional `tracing` object.

    {"name": "L0", ..., "tracing": {"waist_yalm": 0.6, "tracers": "city-wall-tracer"}}

Every key is optional and the defaults do for most maps. The city wall tracer's begin with `city_`; the others but
`tracers` belong to the ray tracer. check() is the trim's schema for it, Tracing what the tracers read."""
import dataclasses
import json

CITY, RAYS = 'city-wall-tracer', 'ray-tracer'
BOTH = 'both'
KEY = 'tracing'


def _number(default, low, high, unit, text):
    return dataclasses.field(default=default, metadata={'low': low, 'high': high, 'unit': unit, 'help': text})


@dataclasses.dataclass(frozen=True)
class Tracing:
    tracers: str = dataclasses.field(default=BOTH, metadata={
        'choices': (BOTH, CITY), 'help': f'which tracers run on the layer: "{BOTH}", or "{CITY}" alone (no natural lines)'})
    city_shortest_line_yalm: float = _number(4.0, 2.0, 8.0, 'yalm', 'a built line standing alone and shorter than this '
                                             'goes (a crate, a stall); the limits for lines that touch others and for '
                                             'loops follow it')
    city_deepest_line_yalm: float = _number(8.0, 5.0, 20.0, 'yalm', 'a built line further than this under the layer\'s '
                                            'top surface goes: it belongs to a floor below')
    waist_yalm: float = _number(1.0, 0.3, 5.0, 'yalm', 'height over the floor of the level rays: a natural wall lower '
                                'than this gives no line')
    cliff_drop_yalm: float = _number(1.0, 0.5, 10.0, 'yalm', 'how far the ground must fall past the floor\'s edge to '
                                     'be a cliff')
    cliff_run_yalm: float = _number(1.0, 0.25, 5.0, 'yalm', 'how far out it may take to fall that much: smaller asks '
                                    'for steeper cliffs')
    reach_yalm: float = _number(2.0, 0.5, 8.0, 'yalm', 'how far past the floor\'s edge a wall or a cliff is looked for')
    gap_yalm: float = _number(3.0, 0.0, 20.0, 'yalm', 'a gap along the floor\'s edge with nothing hit that a line '
                              'still runs over')
    jump_yalm: float = _number(3.0, 0.5, 20.0, 'yalm', 'two neighbouring hits further apart than this break the line')
    shortest_line_yalm: float = _number(8.0, 4.0, 40.0, 'yalm', 'a natural line standing alone and shorter than this '
                                        'goes; the limits for pieces, loops and clutter follow it')
    ignore_objects_sq_yalm: float = _number(40.0, 0.0, 400.0, 'square yalm', 'a hole in the floor smaller than this is '
                                            'a thing standing on it (a rock, a crate), not a wall')
    smoothing_px: float = _number(6.0, 0.0, 20.0, 'px of the 2048 px frame', 'how far each way along a natural line '
                                  'its points are averaged')
    ray_spacing_yalm: float = _number(0.25, 0.1, 1.0, 'yalm', 'distance between rays along the floor\'s edge')

    # The rules that follow a setting, in proportion to it.
    @property
    def rays(self):
        return self.tracers == BOTH

    @property
    def city(self):                               # what city_wall_tracer.lines depends on
        return self.city_shortest_line_yalm, self.city_deepest_line_yalm

    @property
    def city_scale(self):                         # of the city wall tracer's four length limits (its MIN_...)
        return self.city_shortest_line_yalm / 4.0

    @property
    def scale(self):
        return self.shortest_line_yalm / 8.0

    @property
    def min_run(self):                            # yalm: a run of hits shorter than this goes (a post, a trunk)
        return 2.0 * self.scale

    @property
    def min_loop(self):                           # yalm round: ... and a closed line, or a speck of floor
        return 3.0 * self.scale

    @property
    def min_kept(self):                           # yalm: ... and what is left of a natural line cut beside built ones
        return 4.0 * self.scale

    @property
    def clutter(self):                            # yalm: ... and a group of touching strokes that bounds no floor
        return 20.0 * self.scale

    @property
    def min_hole(self):                           # yalm round: a smaller hole in the floor sends out no rays
        return 10.0 * (self.ignore_objects_sq_yalm / 40.0) ** 0.5

    @property
    def cliff_ease_yalm(self):                    # a gentler fall that carries a cliff's line on for a while
        return 2.0 * self.cliff_run_yalm

    def changed(self):
        """{name: value} of the settings that are not the defaults."""
        return {f.name: getattr(self, f.name) for f in FIELDS.values() if getattr(self, f.name) != f.default}


FIELDS = {f.name: f for f in dataclasses.fields(Tracing)}


def of(layer):
    """The Tracing of a trim's layer."""
    return Tracing(**layer.get(KEY, {}))


def check(where, got):
    """Every error of a layer's `tracing`, each naming where it is, the limits and the unit."""
    if not isinstance(got, dict):
        return [f'{where}: an object of settings ({", ".join(FIELDS)})']
    errs = []
    for k, v in got.items():
        f = FIELDS.get(k)
        if f is None:
            errs.append(f'{where}: unknown setting {k!r} ({", ".join(FIELDS)})')
        elif 'choices' in f.metadata:
            if v not in f.metadata['choices']:
                errs.append(f'{where}.{k}: {" or ".join(json.dumps(c) for c in f.metadata["choices"])}, got {json.dumps(v)}')
        elif isinstance(v, bool) or not isinstance(v, (int, float)) or not f.metadata['low'] <= v <= f.metadata['high']:
            errs.append(f'{where}.{k}: a number from {f.metadata["low"]:g} to {f.metadata["high"]:g} '
                        f'{f.metadata["unit"]} (default {f.default:g}), got {json.dumps(v)}')
    return errs


def parse(pairs):
    """['waist_yalm=0.6', ...] -> {'waist_yalm': 0.6}; SystemExit with every error."""
    out, errs = {}, []
    for p in pairs or []:
        k, eq, v = p.partition('=')
        if not eq:
            errs.append(f'{p!r}: say NAME=VALUE, as waist_yalm=0.6')
            continue
        try:
            out[k] = json.loads(v)
        except json.JSONDecodeError:
            out[k] = v
    errs += check('--try', out)
    if errs:
        raise SystemExit('\n'.join(errs))
    return out


def text(changed):
    return ', '.join(f'{k} {v:g}' if isinstance(v, (int, float)) else f'{k} {v}' for k, v in changed.items())


def trim_changes(trim):
    """{layer: its settings that are not the defaults} for the layers of a trim that have any."""
    got = {lay['name']: of(lay).changed() for lay in trim.get('layers', [])}
    return {k: v for k, v in got.items() if v}


def help_text():
    out = ['Settings of a layer\'s walls, all optional (saved in the trim as <layer>.tracing.<name>). Those that begin '
           f'with city_ are the {CITY}\'s (built walls), the others the {RAYS}\'s (natural walls and cliffs):']
    for f in FIELDS.values():
        m = f.metadata
        lim = f'{m["low"]:g} to {m["high"]:g} {m["unit"]}' if 'low' in m else ' or '.join(m['choices'])
        d = f'{f.default:g}' if 'low' in m else f.default
        out.append(f'  {f.name}  {m["help"]} (default {d}; {lim})')
    return '\n'.join(out)
