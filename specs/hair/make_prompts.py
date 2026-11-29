"""hair.json → PROMPTS.md 다시 만들기.  python3 specs/hair/make_prompts.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(H, "hair.json"), encoding="utf-8"))
st = {s["id"]: s for s in d["styles"]}
L = ["# 헤어스타일 설정 스타일 가이드 · 생성 프롬프트 (Genspark)", "",
     f"v{d['version']} ({d['date']}) · 캐릭터마다 시트 11장 — 1~7장은 H00~H19, 8~11장은 v1.1에 더한 H20~H29. 위 줄 = 3/4 앞, 아래 줄 = 같은 머리의 3/4 뒤.",
     "참고 이미지로 `refs/original/{캐릭터}_sheet.png`와 `images/{캐릭터}/E13_neutral.png`를 함께 넣습니다.",
     "받은 시트는 `images/_sheets/hair/{시트}.png`로 저장하고, 앞·뒤 그림을 하나씩 잘라 `images/hair/{캐릭터}/H##_{slug}_front.png`·`_back.png`로 둡니다(512×512 투명).",
     "", "공통 금지어(negative)는 각 시트 아래에 있습니다. 그림 안에 글자가 들어가면 다시 뽑습니다.", ""]
def block(s):
    names = " · ".join(f"{i} {st[i]['ko']}" for i in s["ids"])
    return [f"### `{s['sheet']}` — {names}", "", "```", s["prompt_en"], "```", "", "Negative:", "```", s["negative_en"], "```", ""]
for who, c in d["characters"].items():
    L += [f"## {c['ko']} (`{who}`)", "", f"유지할 것: {c['keep']}", ""] + [f"- {r}" for r in c["rules"]] + [""]
    for s in d["sheets"]:
        if s["who"] == who: L += block(s)
if d.get("catalogs"):
    L += ["## 선택 — 3×3 헤어 카탈로그 포스터", "",
          "H20~H28 아홉 가지를 한 장에 모은 포스터입니다. 아홉 그림마다 앞 바스트업 + 다른 표정 + 오른쪽 아래 둥근 뒷모습 확대, 아래 띠는 비워 둡니다.",
          "머리 이름은 그림에 넣지 않고 `hair.html`의 **3×3 시트 보기**가 붙입니다. 잘라 쓰는 용도가 아니라 미리보기·홍보용입니다.", ""]
    for s in d["catalogs"]: L += block(s)
if d.get("guides"):
    L += ["## 헤어스타일 설정 스타일 가이드 (G1·G2)", "", d.get("guide_note", ""), ""]
    for g in d["guide_types"]: L += [f"- **{g['type']} {g['ko']}** — {g['desc_ko']}"]
    L += ["", "받은 그림은 `images/_sheets/hair/guide/`에 둡니다. 그림 안 글자·숫자·말풍선이 생기면 다시 뽑습니다.", ""]
    names = {g["type"]: g["ko"] for g in d["guide_types"]}
    for g in d["guides"]:
        L += [f"### `{g['guide']}` — {d['characters'][g['who']]['ko']} · {g['type']} {names[g['type']]} ({' · '.join(g['ids'])})", "", "```", g["prompt_en"], "```", "", "Negative:", "```", g["negative_en"], "```", ""]
open(os.path.join(H, "PROMPTS.md"), "w", encoding="utf-8").write("\n".join(L))
