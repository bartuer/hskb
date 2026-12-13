"""biology.hd-ym-2023-var16-18.u16.3 -- checkable measurement of the bar chart (17 focus 1e-B).
The chart (horizontal bars, no value axis) has 3 groups top->bottom LH / DMH / ARC, each with bars
STZ+瘦素 (black) / STZ+生理盐水 (white outline) / 生理盐水 (hatched)  [labels read by opus-5-5, neon, gpt-6-astra: identical].
Bar length = length of the bar's top edge (dark run starting at the category axis).  Run: KB_DIR=<hskb> python3 chart16.py"""
import os, json
import numpy as np
from PIL import Image
KB = os.environ.get('KB_DIR', '.')
P = KB + '/biology/ocr/hd-ym-2023-var16-18/paper/auto/images/a4f0ed77fe025671dcae299436ad17be16fca7b182e84e8a7747abd772949791.jpg'
a = np.array(Image.open(P).convert('L')) < 160
H, W = a.shape
ax = int(np.argmax(a[:, :W // 3].sum(0)))                       # category axis = longest dark vertical line, left third
# every bar (solid, hatched or outlined) has a top edge = a dark horizontal run of length n starting at the axis;
# its next rows repeat n (solid bar body or the 2-3 px thick outline), so take the first row of each new length
runs = []
for y in range(H):
    r = a[y, ax + 1:]; n = 0
    while n < len(r) and r[n]: n += 1
    runs.append(n)
L, prev = [], None
for y, n in enumerate(runs):
    if n > 20 and (prev is None or abs(n - prev) > 2) and not any(abs(n - m) <= 2 for m in runs[max(0, y - 45):y]):
        L.append(n)
    if n > 20: prev = n
assert len(L) == 9, L
G = {'LH': L[0:3], 'DMH': L[3:6], 'ARC': L[6:9]}                    # each = [STZ+瘦素, STZ, 生理盐水]
out = {}
for k, (lep, stz, sal) in G.items():
    out[k] = {'STZ+leptin': lep, 'STZ': stz, 'saline': sal,
              'STZ_activation': stz - sal, 'leptin_drop': stz - lep,
              'leptin_drop_share_of_activation': round((stz - lep) / (stz - sal), 2)}
print(json.dumps(out, indent=1))
best = max(out, key=lambda k: out[k]['leptin_drop'])
print('largest leptin-induced drop (abs px and share):', best, out[best]['leptin_drop'], out[best]['leptin_drop_share_of_activation'])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chart16.out.json'), 'w'), indent=1)
