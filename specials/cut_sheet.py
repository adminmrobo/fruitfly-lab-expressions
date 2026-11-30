# -*- coding: utf-8 -*-
"""4×2 동작 시트를 투명 배경 프레임 8장으로 자른다.
python3 specials/cut_sheet.py images/_sheets/motion/F4_fly.png fruitfly F4
- 구역을 고르게 나누고 구역 테두리(격자선) 안쪽만 쓴다.
- 구역 둘레에서 배경색을 재고, 둘레와 이어진 배경색 영역만 지운다(날개처럼 안쪽의 비슷한 색은 남김).
- 8개 구역 모두 같은 자르기 상자(구역 기준 위치)를 써서 점프 높이·발 기준선을 보존한다.
- 결과: images/motions/{who}/{ID}_fNN.webp (무손실) 와 frame_size·ground_y 를 출력."""
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, who, sid = sys.argv[1], sys.argv[2], sys.argv[3]
TOL = float(sys.argv[4]) if len(sys.argv) > 4 else 26.0
INSET = 9
im = np.array(Image.open(os.path.join(ROOT, src)).convert("RGB")).astype(np.int16)
H, W, _ = im.shape
cw, chh = W / 4, H / 2
cells = []
for r in range(2):
    for c in range(4):
        x0, x1 = int(round(c * cw)) + INSET, int(round((c + 1) * cw)) - INSET
        y0, y1 = int(round(r * chh)) + INSET, int(round((r + 1) * chh)) - INSET
        cell = im[y0:y1, x0:x1]
        ring = np.concatenate([cell[:3].reshape(-1, 3), cell[-3:].reshape(-1, 3), cell[:, :3].reshape(-1, 3), cell[:, -3:].reshape(-1, 3)])
        bg = np.median(ring, 0)
        dist = np.sqrt(((cell - bg) ** 2).sum(-1))
        near = dist < TOL
        lab, n = ndimage.label(near)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        bgmask = np.isin(lab, list(edge))
        alpha = np.where(bgmask, 0, 255).astype(np.uint8)
        # 작은 떠다니는 조각(노이즈) 지우기
        fg, m = ndimage.label(alpha > 0)
        if m:
            sizes = ndimage.sum(np.ones_like(fg), fg, range(1, m + 1))
            for i, s in enumerate(sizes, 1):
                if s < 40:
                    alpha[fg == i] = 0
        rgba = np.dstack([cell.astype(np.uint8), alpha])
        cells.append(rgba)
# 같은 크기로 맞추기(구역 크기가 1px씩 다를 수 있음)
h = min(c.shape[0] for c in cells); w = min(c.shape[1] for c in cells)
cells = [c[:h, :w] for c in cells]
ys, xs = [], []
for c in cells:
    a = np.argwhere(c[..., 3] > 0)
    ys += [a[:, 0].min(), a[:, 0].max()]; xs += [a[:, 1].min(), a[:, 1].max()]
M = 4
y0, y1 = max(0, min(ys) - M), min(h, max(ys) + M + 1)
x0, x1 = max(0, min(xs) - M), min(w, max(xs) + M + 1)
out_dir = os.path.join(ROOT, f"images/motions/{who}")
os.makedirs(out_dir, exist_ok=True)
frames, bottoms = [], []
for i, c in enumerate(cells, 1):
    crop = c[y0:y1, x0:x1]
    p = f"images/motions/{who}/{sid}_f{i:02d}.webp"
    Image.fromarray(crop, "RGBA").save(os.path.join(ROOT, p), lossless=True, quality=100, method=6)
    frames.append(p)
    a = np.argwhere(crop[..., 3] > 0); bottoms.append(int(a[:, 0].max()))
# 발 기준선: 서 있는 프레임들의 가장 아래(점프 프레임은 위에 있으므로 최댓값)
ground = int(np.percentile(bottoms, 75))
print(json.dumps({"id": sid, "frame_size": [int(x1 - x0), int(y1 - y0)], "ground_y": ground, "frames": frames, "bottoms": bottoms}))
