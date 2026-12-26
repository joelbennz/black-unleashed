"""Split EDL ranges to remove quiet gaps reported (in cut time) by the quality gate."""
import json, sys
from pathlib import Path
P = Path(sys.argv[1]); gaps = [tuple(map(float, g.split(':'))) for g in sys.argv[2:]]  # cut_start:dur
tl = json.loads((P / 'edit/cut_timeline.json').read_text())
f = P / 'edit/edl.json'; e = json.loads(f.read_text())
src_gaps = []
for q, d in gaps:
    s = next(s for s in tl['segments'] if s['out_start'] <= q < s['out_end'])
    a = s['src_start'] + q - s['out_start']; src_gaps.append((a, a + d))
out = []
for r in e['ranges']:
    pieces = [dict(r)]
    for a, b in src_gaps:
        nxt = []
        for p in pieces:
            if p['start'] < a and b < p['end']:
                p1 = dict(p, end=round(a + 0.03, 3)); p2 = dict(p, start=round(b - 0.035, 3), id=p['id'] + 'b'); nxt += [p1, p2]
            elif p['start'] < a < p['end'] <= b + 0.02:
                nxt.append(dict(p, end=round(a + 0.03, 3)))
            elif a - 0.02 <= p['start'] < b < p['end']:
                nxt.append(dict(p, start=round(b - 0.035, 3)))
            else:
                nxt.append(p)
        pieces = nxt
    out += pieces
e['ranges'] = out; f.write_text(json.dumps(e, ensure_ascii=False, indent=1)); print(len(out), src_gaps)
