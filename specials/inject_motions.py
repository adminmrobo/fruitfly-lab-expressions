# -*- coding: utf-8 -*-
"""motions*.html 7개 언어판에 필살기 쇼케이스를 넣는다(여러 번 돌려도 같은 결과).
python3 specials/build_specials.py && python3 specials/inject_motions.py"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "specs/specials/specials.json"), encoding="utf-8"))
MJ = json.load(open(os.path.join(ROOT, "specs/motions/motions.json"), encoding="utf-8"))
FILES = {"ko": "motions.html", "en": "motions.en.html", "zh": "motions.zh.html", "ja": "motions.ja.html",
         "uz": "motions.uz.html", "ru": "motions.ru.html", "vi": "motions.vi.html"}
LINK = {"ko": "필살기 쇼케이스", "en": "Special-Move Showcase", "zh": "必杀技展示", "ja": "必殺技ショーケース",
        "uz": "Maxsus zarbalar ko'rgazmasi", "ru": "Витрина суперприёмов", "vi": "Trưng bày tuyệt chiêu"}
PRE = {"ko": "필살기 · ", "en": "Special · ", "zh": "必杀技 · ", "ja": "必殺技・", "uz": "Maxsus zarba · ", "ru": "Суперприём · ", "vi": "Tuyệt chiêu · "}
NAMES = {m["id"]: m["name"] for m in DATA["moves"]}
VER = "v1.0"

for lang, fn in FILES.items():
    p = os.path.join(ROOT, fn)
    h = open(p, encoding="utf-8").read()
    # 1) 링크
    h = re.sub(r' · <a href="#special" data-spx>[^<]*</a>', "", h)
    h = re.sub(r'(<p class="links"><a href="[^"]*">[^<]*</a>)', r'\1' + f' · <a href="#special" data-spx>{LINK[lang]} ↓</a>', h, count=1)
    # 2) 자리
    h = h.replace('<main><section id="special" class="spx-sec"></section>', "<main>")
    h = h.replace('<main><div class="grid" id="grid"></div></main>', '<main><section id="special" class="spx-sec"></section><div class="grid" id="grid"></div></main>')
    # 3) 스크립트
    h = re.sub(r"<!-- spx:script -->.*?<!-- /spx:script -->\n?", "", h, flags=re.S)
    tag = ('<!-- spx:script -->\n<style>.spx-sec{padding:28px 0 8px;border-bottom:1px solid var(--line)}.spx-sec h2{margin:0 0 4px;font-size:24px}.spx-lede{color:var(--mute);margin:0;max-width:820px}</style>\n'
           f'<script src="specials/specials-data.js?{VER}"></script><script src="specials/specials.js?{VER}"></script>\n'
           f"<script>SPX.mount(document.getElementById('special'),{{lang:'{lang}',who:'doctor'}})</script>\n<!-- /spx:script -->\n")
    h = h.replace("<!-- lab-kg:script -->", tag + "<!-- lab-kg:script -->", 1)
    # 4) 갤러리 데이터 planned (초파리·주판봇 새 시트 F4~F6 · R3~R5)
    m = re.search(r'(<script type="application/json" id="data">)(.*?)(</script>)', h, re.S)
    d = json.loads(m.group(2))
    planned = []
    for q in MJ["planned"]:
        q = dict(q)
        if q["id"] in NAMES:
            q["title"] = PRE[lang] + NAMES[q["id"]][lang]
        planned.append(q)
    d["planned"] = planned
    have = {x["id"] for x in d["sheets"]}
    for q in MJ["sheets"]:
        if q["id"] not in have and q["id"] in NAMES:
            q = dict(q); q["title"] = PRE[lang] + NAMES[q["id"]][lang]
            d["sheets"].append(q)
    # 갤러리 첫 문단의 시트·프레임 수
    ns, nf = len(d["sheets"]), sum(len(x.get("frames", [])) for x in d["sheets"])
    h = re.sub(r'(<p class="lede">.*?)</p>', lambda mm: mm.group(1).replace("59", str(ns)).replace("464", str(nf)) + "</p>", h, count=1, flags=re.S)
    h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False) + h[m.end(2):]
    open(p, "w", encoding="utf-8").write(h)
    print(fn, "ok")
