# -*- coding: utf-8 -*-
"""4×2 동작 시트를 투명 배경 프레임 8장으로 자른다 (cut_sheet.py 2판).
python3 specials/cut_sheet_v2.py images/_sheets/motion/A11_asst.png haru A11 --air 3 [--inset 16] [--tol 26]

cut_sheet.py와 같은 방식에 두 가지를 더했다.
1) 칸 경계선 지우기: 구역 둘레에 닿고, 길고 가는(가로·세로 한쪽이 구역의 70% 이상, 다른 쪽 6px 이하) 조각은
   격자선으로 보고 지운다. 안쪽 여백(inset)도 넓혀 흰 경계가 넓은 시트를 받는다.
2) 줄마다 발 높이 맞추기: 생성기가 줄마다 캐릭터를 칸 안 다른 높이에 그리는 일이 있어서,
   공중 프레임(--air, 1부터)을 뺀 프레임들의 발 높이 중앙값을 줄마다 재고, 1줄 높이에 맞춰 줄 전체를 옮긴다.
   공중 프레임은 자기 줄과 같은 만큼만 옮겨 뜬 높이를 지킨다.
결과: images/motions/{who}/{ID}_fNN.webp (무손실)와 frame_size·ground_y·ref_frame 을 JSON으로 출력한다."""
import sys, os, json, argparse
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("who"); ap.add_argument("sid")
ap.add_argument("--air", default="", help="공중 프레임 번호(쉼표), 예: 3")
ap.add_argument("--inset", type=int, default=16)
ap.add_argument("--tol", type=float, default=26.0)
a = ap.parse_args()
AIR = {int(x) for x in a.air.split(",") if x.strip()}

im = np.array(Image.open(os.path.join(ROOT, a.src)).convert("RGB")).astype(np.int16)
H, W, _ = im.shape
cw, chh = W / 4, H / 2
cells = []
for r in range(2):
    for c in range(4):
        x0, x1 = int(round(c * cw)) + a.inset, int(round((c + 1) * cw)) - a.inset
        y0, y1 = int(round(r * chh)) + a.inset, int(round((r + 1) * chh)) - a.inset
        cell = im[y0:y1, x0:x1]
        ring = np.concatenate([cell[:3].reshape(-1, 3), cell[-3:].reshape(-1, 3), cell[:, :3].reshape(-1, 3), cell[:, -3:].reshape(-1, 3)])
        bg = np.median(ring, 0)
        near = np.sqrt(((cell - bg) ** 2).sum(-1)) < a.tol
        lab, n = ndimage.label(near)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        alpha = np.where(np.isin(lab, list(edge)), 0, 255).astype(np.uint8)
        fg, m = ndimage.label(alpha > 0)
        ch_, cw_ = alpha.shape
        for i, sl in enumerate(ndimage.find_objects(fg), 1):
            hh, ww = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            size = int((fg[sl] == i).sum())
            touches = sl[0].start == 0 or sl[1].start == 0 or sl[0].stop == ch_ or sl[1].stop == cw_
            line = (ww >= 0.7 * cw_ and hh <= 6) or (hh >= 0.7 * ch_ and ww <= 6)
            if size < 40 or (touches and line):
                alpha[fg == i] = 0
        cells.append(np.dstack([cell.astype(np.uint8), alpha]))
h = min(c.shape[0] for c in cells); w = min(c.shape[1] for c in cells)
cells = [c[:h, :w] for c in cells]

def bottom(c):
    ys = np.argwhere(c[..., 3] > 0)[:, 0]
    return int(ys.max())

# 줄마다 발 높이 맞추기
rows = [list(range(0, 4)), list(range(4, 8))]
ground_row = []
for rr in rows:
    bs = [bottom(cells[i]) for i in rr if (i + 1) not in AIR]
    ground_row.append(int(np.median(bs)))
target = ground_row[0]
shifted = []
for ri, rr in enumerate(rows):
    dy = target - ground_row[ri]
    for i in rr:
        c = cells[i]
        out = np.zeros_like(c)
        if dy >= 0:
            out[dy:] = c[:h - dy]
        else:
            out[:h + dy] = c[-dy:]
        shifted.append(out)
cells = shifted

ys, xs = [], []
for c in cells:
    p = np.argwhere(c[..., 3] > 0)
    ys += [p[:, 0].min(), p[:, 0].max()]; xs += [p[:, 1].min(), p[:, 1].max()]
M = 4
y0, y1 = max(0, min(ys) - M), min(h, max(ys) + M + 1)
x0, x1 = max(0, min(xs) - M), min(w, max(xs) + M + 1)
out_dir = os.path.join(ROOT, f"images/motions/{a.who}")
os.makedirs(out_dir, exist_ok=True)
frames, bottoms, heights = [], [], []
for i, c in enumerate(cells, 1):
    crop = c[y0:y1, x0:x1]
    p = f"images/motions/{a.who}/{a.sid}_f{i:02d}.webp"
    Image.fromarray(crop, "RGBA").save(os.path.join(ROOT, p), lossless=True, quality=100, method=6)
    frames.append(p)
    q = np.argwhere(crop[..., 3] > 0)
    bottoms.append(int(q[:, 0].max())); heights.append(int(q[:, 0].max() - q[:, 0].min()))
ground = int(np.median([b for k, b in enumerate(bottoms, 1) if k not in AIR]))
ref = int(np.argmax(heights)) + 1  # 키가 가장 큰(똑바로 선) 프레임
print(json.dumps({"id": a.sid, "frame_size": [int(x1 - x0), int(y1 - y0)], "ground_y": ground, "ref_frame": ref,
                  "frames": frames, "bottoms": bottoms, "row_shift": [0, target - ground_row[1]]}))
