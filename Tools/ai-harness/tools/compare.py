#!/usr/bin/env python3
"""Compare exact-size screenshots; produce difference/overlay and JSON metrics."""
import json, sys
from pathlib import Path
from PIL import Image, ImageChops

if len(sys.argv) != 4:
    raise SystemExit('Usage: compare.py reference.png actual.png output_prefix')
ref_path, actual_path, prefix = sys.argv[1:]
a = Image.open(ref_path).convert('RGB')
b = Image.open(actual_path).convert('RGB')
if a.size != b.size:
    raise SystemExit(f'Viewport mismatch: reference {a.size}, actual {b.size}; do not resize to conceal differences')
out = Path(prefix)
out.parent.mkdir(parents=True, exist_ok=True)
diff = ImageChops.difference(a, b)
diff.save(str(out) + '-diff.png')
Image.blend(a, b, .5).save(str(out) + '-overlay.png')
# Difference ratio counts pixels whose largest RGB channel difference exceeds 24.
px = list(diff.getdata())
changed = sum(max(p) > 24 for p in px)
ratio = changed / len(px)
metrics = {'reference': ref_path, 'actual': actual_path, 'width': a.width, 'height': a.height,
           'pixel_threshold': 24, 'mismatch_ratio': round(ratio, 6), 'pass': ratio <= 0.03,
           'note': 'Heuristic only; visually inspect diff and overlay.'}
Path(str(out) + '-metrics.json').write_text(json.dumps(metrics, indent=2))
print(json.dumps(metrics, indent=2))
raise SystemExit(0 if metrics['pass'] else 1)
