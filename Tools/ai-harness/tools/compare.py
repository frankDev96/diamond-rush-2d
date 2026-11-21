#!/usr/bin/env python3
"""Compare exact-size screenshots; produce difference/overlay and JSON metrics."""
import argparse, json, sys
from pathlib import Path
from PIL import Image, ImageChops

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('reference', help='immutable reference image')
parser.add_argument('actual', help='captured image')
parser.add_argument('output_prefix', help='path prefix for diff/overlay/metrics')
parser.add_argument('--max-mismatch-ratio', type=float, default=0.03)
parser.add_argument('--pixel-threshold', type=int, default=24)
args = parser.parse_args()
ref_path, actual_path, prefix = args.reference, args.actual, args.output_prefix
a = Image.open(ref_path).convert('RGB')
b = Image.open(actual_path).convert('RGB')
if a.size != b.size:
    raise SystemExit(f'Viewport mismatch: reference {a.size}, actual {b.size}; do not resize to conceal differences')
if not 0 <= args.max_mismatch_ratio <= 1:
    raise SystemExit('--max-mismatch-ratio must be between 0 and 1')
if not 0 <= args.pixel_threshold <= 255:
    raise SystemExit('--pixel-threshold must be between 0 and 255')
out = Path(prefix)
out.parent.mkdir(parents=True, exist_ok=True)
diff = ImageChops.difference(a, b)
diff.save(str(out) + '-diff.png')
Image.blend(a, b, .5).save(str(out) + '-overlay.png')
# Difference ratio counts pixels whose largest RGB channel difference exceeds the configured threshold.
px = list(diff.getdata())
changed = sum(max(p) > args.pixel_threshold for p in px)
ratio = changed / len(px)
metrics = {'reference': ref_path, 'actual': actual_path, 'width': a.width, 'height': a.height,
           'pixel_threshold': args.pixel_threshold, 'mismatch_ratio': round(ratio, 6),
           'max_mismatch_ratio': args.max_mismatch_ratio, 'pass': ratio <= args.max_mismatch_ratio,
           'note': 'Heuristic only; visually inspect diff and overlay.'}
Path(str(out) + '-metrics.json').write_text(json.dumps(metrics, indent=2))
print(json.dumps(metrics, indent=2))
raise SystemExit(0 if metrics['pass'] else 1)
