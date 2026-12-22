"""What a session cost that ended without claude's result (it was killed): its transcript has the tokens of every call, and
the list prices make dollars of them. On sessions that ended well this is claude's own figure to the cent; for a killed
one it is an estimate, as the transcript may lack the call that was cut off."""
import json
from datetime import datetime

# USD per million tokens: input, output, cache read (list prices of 2026-12). A model that is not here has no dollars.
PRICES = {'claude-opus-5-6': (4, 20, .2), 'claude-opus-5-5': (4, 20, .2), 'claude-sonnet-5-6': (2, 10, .1),
          'claude-sonnet-5-5': (2, 10, .1), 'claude-fable-5-2': (8, 40, .2)}
WRITE_5M, WRITE_1H = 1.25, 2                # times the input price: tokens written to the cache for 5 minutes, an hour
TOKENS = ('input_tokens', 'output_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')


def _usd(model, u):
    """The price of one call, or None where it is not sure."""
    if model not in PRICES or u.get('speed') not in (None, 'standard') or u.get('service_tier') not in (None, 'standard') or \
            u.get('inference_geo') not in (None, '', 'global', 'not_available') or \
            any((u.get('server_tool_use') or {}).values()):
        return None
    given, out, read = PRICES[model]
    kept = u.get('cache_creation') or {}
    five, hour = kept.get('ephemeral_5m_input_tokens') or 0, kept.get('ephemeral_1h_input_tokens') or 0
    if five + hour != (u.get('cache_creation_input_tokens') or 0):
        return None
    return ((u.get('input_tokens') or 0) * given + (u.get('output_tokens') or 0) * out +
            (u.get('cache_read_input_tokens') or 0) * read + five * given * WRITE_5M + hour * given * WRITE_1H) / 1e6


def of_transcript(path, since):
    """({tokens by kind}, USD or None) of the calls in the transcript since then (seconds); ({}, None) without any."""
    calls = {}
    try:
        with open(path, encoding='utf-8', errors='replace') as fh:
            for line in fh:
                try:
                    x = json.loads(line)
                    m = x['message']
                    if x['type'] == 'assistant' and m.get('usage') and m.get('model') != '<synthetic>' and \
                            datetime.fromisoformat(x['timestamp'].replace('Z', '+00:00')).timestamp() >= since:
                        calls[m['id']] = (m.get('model'), m['usage'])     # a line per block of an answer: the last counts
                except (ValueError, KeyError, TypeError, AttributeError):
                    continue                      # half a line, or a kind of its own
    except (OSError, TypeError):
        return {}, None
    if not calls:
        return {}, None
    usd = [_usd(m, u) for m, u in calls.values()]
    return {k: sum(u.get(k) or 0 for _, u in calls.values()) for k in TOKENS}, \
        None if None in usd else round(sum(usd), 6)
