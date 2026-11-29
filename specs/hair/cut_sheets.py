import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
"""Genspark 헤어 시트(8~11장) → 512×512 투명 앞·뒤 그림.
쓰는 법: python3 specs/hair/cut_sheets.py <시트 폴더> . <미리보기 폴더>
시트를 위·아래 줄과 그림 사이 빈 곳으로 나누고, 테두리와 이어진 회색 배경만 지운 뒤 가운데·아래 맞춤."""
src, repo, out_preview = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(f"{repo}/specs/hair/hair.json"))
st = {s["id"]: s for s in d["styles"]}

def segments(prof, n, minrun):
    on = prof > 0
    runs=[]; i=0
    while i < len(on):
        if on[i]:
            j=i
            while j < len(on) and on[j]: j+=1
            runs.append([i,j]); i=j
        else: i+=1
    # merge runs separated by small gaps until we have n
    while len(runs) > n:
        gaps=[runs[k+1][0]-runs[k][1] for k in range(len(runs)-1)]
        k=int(np.argmin(gaps)); runs[k][1]=runs[k+1][1]; del runs[k+1]
    return runs

def cut(path, ncols):
    im = Image.open(path).convert("RGB"); a = np.asarray(im).astype(int)
    H, W, _ = a.shape
    border = np.concatenate([a[:4].reshape(-1,3), a[-4:].reshape(-1,3), a[:, :4].reshape(-1,3), a[:, -4:].reshape(-1,3)])
    bg = np.median(border, axis=0)
    dist = np.abs(a - bg).max(axis=2)
    bgl = dist <= 8
    lab, n = ndi.label(bgl)
    sizes = ndi.sum(bgl, lab, range(1, n+1))
    edge = set(np.unique(np.concatenate([lab[0], lab[:,0], lab[:,-1]]))) - {0}
    keep_bg = np.zeros(n+1, bool)
    for k in range(1, n+1):
        if k in edge: keep_bg[k] = True
    bgmask = keep_bg[lab]
    fg = ~bgmask
    tight = dist <= 5
    lab2, n2 = ndi.label(tight & ~bgmask)
    if n2:
        sz = ndi.sum(np.ones_like(lab2), lab2, range(1, n2+1))
        big = np.zeros(n2+1, bool); big[1:] = sz > 250
        bgmask |= big[lab2]
        fg = ~bgmask
    near = ndi.binary_dilation(bgmask, iterations=1) & (dist <= 20)
    fg &= ~near
    fg = ndi.binary_opening(fg, iterations=1)
    rows = segments(fg.sum(axis=1) > 3, 2, 0) if False else segments((fg.sum(axis=1) > 3).astype(int), 2, 0)
    cells = []
    for r0, r1 in rows:
        cols = segments((fg[r0:r1].sum(axis=0) > 3).astype(int), ncols, 0)
        cells.append([(r0, r1, c0, c1) for c0, c1 in cols])
    rgba = np.dstack([a.astype(np.uint8), np.where(fg, 255, 0).astype(np.uint8)])
    return Image.fromarray(rgba, "RGBA"), cells

def fit(img):
    bb = img.getbbox(); img = img.crop(bb)
    s = min(492 / img.width, 492 / img.height)
    img = img.resize((max(1, round(img.width*s)), max(1, round(img.height*s))), Image.NEAREST if s >= 1 else Image.LANCZOS)
    c = Image.new("RGBA", (512, 512), (0,0,0,0))
    c.paste(img, ((512 - img.width)//2, 502 - img.height), img)
    # hard alpha for pixel look
    r,g,b,al = c.split(); al = al.point(lambda v: 255 if v >= 128 else 0)
    c.putalpha(al)
    return c

report = []; thumbs = []
for sh in d["sheets"]:
    n = int(sh["sheet"].rsplit("_",1)[1])
    if n < 8: continue
    f = f"{src}/{sh['sheet']}.png"
    img, cells = cut(f, len(sh["ids"]))
    ok = len(cells) == 2 and all(len(r) == len(sh["ids"]) for r in cells)
    report.append((sh["sheet"], [len(r) for r in cells], ok))
    for ri, kind in enumerate(("front", "back")):
        for ci, hid in enumerate(sh["ids"]):
            r0, r1, c0, c1 = cells[ri][ci]
            piece = fit(img.crop((c0, r0, c1, r1)))
            dst = f"{repo}/" + st[hid]["per"][sh["who"]][kind]
            piece.quantize(colors=255, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(dst, optimize=True, transparency=255) if False else piece.save(dst, optimize=True)
            thumbs.append((sh["who"], hid, kind, dst))
for r in report: print(r)
# preview: per character grid on checker
from PIL import ImageDraw
for who in ("haru","sia","moa"):
    ts = [t for t in thumbs if t[0]==who]
    ids = sorted({t[1] for t in ts})
    P = Image.new("RGB", (len(ids)*130, 2*130), (60,140,90))
    for i, hid in enumerate(ids):
        for j, kind in enumerate(("front","back")):
            t = next(x for x in ts if x[1]==hid and x[2]==kind)
            im = Image.open(t[3]).resize((128,128))
            P.paste(im, (i*130, j*130), im)
    P.save(f"{out_preview}/cut_{who}.png")
