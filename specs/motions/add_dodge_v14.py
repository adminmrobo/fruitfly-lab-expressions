"""동작 팩 fight 1.4 (예정): 회피 시트 D11·A11과 '이 동작을 쓰는 사이트(used_by)'를 넣는다.

여러 번 돌려도 같은 결과가 나온다.
  python3 specs/motions/add_dodge_v14.py

하는 일
  1) specs/motions/motions.json 의 planned 에 D11·A11, used_by 에 사이트 목록을 넣는다
  2) specs/motions/PROMPTS_v1.4.md (생성 지시문)를 쓴다
  3) motions*.html 7개 언어판의 내장 데이터(planned·used_by)를 맞추고,
     '이 동작을 쓰는 사이트' 섹션과 머리말 바로가기를 넣는다
그림을 받으면: 시트를 images/_sheets/motion/D11_doc.png · A11_asst.png 로 저장하고 자른 뒤,
planned 의 항목을 sheets 로 옮긴다(frames·frame_size·ground_y·ref_frame 채움).
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MJ_PATH = os.path.join(ROOT, "specs/motions/motions.json")
LANGS = ["ko", "en", "zh", "ja", "uz", "ru", "vi"]
FILES = {"ko": "motions.html", **{l: f"motions.{l}.html" for l in LANGS if l != "ko"}}

MJ = json.load(open(MJ_PATH, encoding="utf-8"))
CH = MJ["characters"]

TAIL = ("Same face, same proportions, same colors in every frame; only the pose changes. {rule} "
        "16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), "
        "2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, "
        "every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, "
        "flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, "
        "no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, "
        "no motion lines, no speed lines, no afterimages.")

def prompt(ch, face, back):
    c = CH[ch]
    side = "RIGHT" if face == "right" else "LEFT"
    extra = " Do not mirror; keep the white hair streak on the same side as in the attached reference." if ch == "doctor" else " Do not mirror."
    return (f"Pixel art sprite sheet of one original character: {c['look_en']}, side view (3/4 toward the viewer). "
            f"IMPORTANT: the character faces {side} in every frame (looking toward the {side.lower()} edge of the image, "
            f"the opponent is on the {side} side).{extra} Grid 4 columns x 2 rows, aspect ratio 16:9. "
            f"Row 1: back-step dodge, 4 frames: ready stance with fists up; lean the upper body back away from an incoming punch from the {side}; "
            f"quick hop backward toward the {back}, both feet off the ground a little; land and settle in the ready stance, still facing {side}. "
            f"Row 2: duck dodge, 4 frames: bend the knees quickly; duck low with the head down and both forearms raised near the head; "
            f"stay crouched low, eyes still looking to the {side}; spring back up to the ready stance. "
            + TAIL.format(rule=c["rule"]))

T = {  # 언어별 문구
    "title": {"ko": "기본 E · 회피 (뒤로 피하기·숙여 피하기)", "en": "Base E · dodge (back-step, duck)", "zh": "基础 E · 闪避（后撤步·下蹲）",
              "ja": "基本E · 回避（バックステップ・しゃがみ）", "uz": "Asosiy E · chetlanish (orqaga qadam, egilish)",
              "ru": "Базовое E · уклонение (шаг назад, нырок)", "vi": "Cơ bản E · né (lùi bước, cúi né)"},
    "use": {"ko": "회피 버튼·행동 축 '회피'. markov_player의 공격·방어·회피·스킬 예측 무대",
            "en": "Dodge button, 'dodge' action axis. Attack·guard·dodge·skill prediction stage in markov_player",
            "zh": "闪避按钮、行动轴「闪避」。markov_player 的攻击·防御·闪避·技能预测舞台",
            "ja": "回避ボタン・行動軸「回避」。markov_player の攻撃・防御・回避・スキル予測ステージ",
            "uz": "Chetlanish tugmasi, 'chetlanish' harakat o'qi. markov_player dagi hujum·himoya·chetlanish·mahorat bashorati sahnasi",
            "ru": "Кнопка уклонения, ось действия «уклонение». Сцена предсказания атаки·блока·уклонения·навыка в markov_player",
            "vi": "Nút né, trục hành động 'né'. Sân khấu dự đoán tấn công·đỡ·né·kỹ năng trong markov_player"},
    "h2": {"ko": "이 동작을 쓰는 사이트", "en": "Sites that use these motions", "zh": "使用这些动作的网站", "ja": "この動作を使うサイト",
           "uz": "Ushbu harakatlardan foydalanadigan saytlar", "ru": "Сайты, где используются эти движения", "vi": "Các trang dùng những chuyển động này"},
    "lede": {"ko": "이 라이브러리의 동작 프레임을 가져다 쓰는 해설 페이지입니다. 새 사이트가 생기면 motions.json의 used_by에 한 줄을 더하고 add_dodge_v14.py를 다시 돌립니다.",
             "en": "Explainer pages that use frames from this library. To add a site, add a line to used_by in motions.json and run add_dodge_v14.py again.",
             "zh": "使用本库动作帧的讲解页面。新增网站时，在 motions.json 的 used_by 中加一行，再运行 add_dodge_v14.py。",
             "ja": "このライブラリの動作フレームを使う解説ページです。サイトを追加するときは motions.json の used_by に1行足し、add_dodge_v14.py を再実行します。",
             "uz": "Ushbu kutubxona kadrlaridan foydalanadigan tushuntirish sahifalari. Yangi sayt qo'shish uchun motions.json dagi used_by ga bir qator qo'shing va add_dodge_v14.py ni qayta ishga tushiring.",
             "ru": "Поясняющие страницы, которые берут кадры из этой библиотеки. Чтобы добавить сайт, допишите строку в used_by в motions.json и снова запустите add_dodge_v14.py.",
             "vi": "Các trang giải thích dùng khung hình từ thư viện này. Để thêm trang, thêm một dòng vào used_by trong motions.json rồi chạy lại add_dodge_v14.py."},
    "link": {"ko": "쓰는 사이트 ↓", "en": "Used by ↓", "zh": "使用网站 ↓", "ja": "使用サイト ↓", "uz": "Foydalanuvchi saytlar ↓", "ru": "Где используется ↓", "vi": "Trang sử dụng ↓"},
    "uses": {"ko": "쓰는 시트", "en": "Sheets used", "zh": "使用的图", "ja": "使うシート", "uz": "Foydalaniladigan varaqlar", "ru": "Листы", "vi": "Bảng dùng"},
    "planned": {"ko": "예정", "en": "planned", "zh": "计划中", "ja": "予定", "uz": "rejada", "ru": "в планах", "vi": "dự kiến"},
    "v14": {"ko": "회피(박사 D11 · 하루 A11, 뒤로 피하기·숙여 피하기)는 1.4에서 더했습니다.",
            "en": "Dodge (doctor D11 · Haru A11: back-step and duck) was added in 1.4.",
            "zh": "闪避（博士 D11 · Haru A11：后撤步·下蹲）在 1.4 中加入。",
            "ja": "回避（博士 D11 · ハル A11：バックステップ・しゃがみ）は 1.4 で追加しました。",
            "uz": "Chetlanish (doktor D11 · Haru A11: orqaga qadam va egilish) 1.4 da qo'shildi.",
            "ru": "Уклонение (доктор D11 · Хару A11: шаг назад и нырок) добавлено в 1.4.",
            "vi": "Né (tiến sĩ D11 · Haru A11: lùi bước và cúi né) được thêm ở bản 1.4."},
    "repo": {"ko": "저장소", "en": "repository", "zh": "仓库", "ja": "リポジトリ", "uz": "ombor", "ru": "репозиторий", "vi": "kho mã"},
}

USED_BY = [{
    "id": "markov_player",
    "title": {"ko": "플레이어의 다음 수 — 마르코프 모델로 읽는 게임 행동",
              "en": "The Player's Next Move — reading game behavior with Markov models",
              "zh": "玩家的下一步——用马尔可夫模型解读游戏行为",
              "ja": "プレイヤーの次の一手 — マルコフモデルで読むゲーム行動",
              "uz": "O'yinchining keyingi yurishi — Markov modellari bilan o'yin xulqini o'qish",
              "ru": "Следующий ход игрока — игровое поведение через марковские модели",
              "vi": "Nước đi tiếp theo của người chơi — đọc hành vi game bằng mô hình Markov"},
    "url": "https://adminmrobo.github.io/markov_player/",
    "repo": "https://github.com/adminmrobo/markov_player",
    "uses": [["A3", "jab·guard·hit"], ["A11", "dodge"], ["A6", "gd_kick"], ["D3", "jab·guard·hit"], ["D7", "backprop_counter"], ["D11", "dodge"]],
    "status": "live",
    "note": {"ko": "조수(하루)가 공격(잽)·방어(가드)·회피·스킬(필살기)로 움직이고, 박사가 마르코프 모델의 예측대로 막습니다. 맞히면 역전파 카운터, 틀리면 피격. 회피는 A11 뒤로 피하기를 씁니다.",
             "en": "Haru moves with attack (jab), guard, dodge and skill (special); the doctor blocks as the Markov model predicts — a counter when right, a hit when wrong. Dodge uses the A11 back-step.",
             "zh": "助手（Haru）以攻击（刺拳）·防御（格挡）·闪避·技能（必杀技）行动，博士按马尔可夫模型的预测格挡；猜中则逆传播反击，猜错则受击。闪避使用 A11 后撤步。",
             "ja": "助手（ハル）が攻撃（ジャブ）・防御（ガード）・回避・スキル（必殺技）で動き、博士がマルコフモデルの予測どおりに受けます。当たれば逆伝播カウンター、外れれば被弾。回避は A11 のバックステップを使います。",
             "uz": "Yordamchi (Haru) hujum (zarba), himoya, chetlanish va mahorat (maxsus zarba) bilan harakat qiladi; doktor Markov modeli bashoratiga ko'ra to'sadi — to'g'ri bo'lsa qarshi zarba, xato bo'lsa shikast. Chetlanish uchun A11 orqaga qadam ishlatiladi.",
             "ru": "Ассистент (Хару) атакует (джеб), ставит блок, уклоняется и применяет навык (спецприём); доктор защищается по предсказанию марковской модели: угадал — контрудар, ошибся — получает удар. Для уклонения — шаг назад из A11.",
             "vi": "Trợ lý (Haru) dùng tấn công (jab), đỡ, né và kỹ năng (chiêu đặc biệt); tiến sĩ đỡ theo dự đoán của mô hình Markov — đúng thì phản đòn, sai thì trúng đòn. Sẽ dùng khi có bảng né (A11)."},
}]

def planned_entries(lang):
    out = []
    for sid, ch, who, key, face, back, mir in [("D11", "doctor", "doctor", "doc_fight_d11", "right", "LEFT", "A11"),
                                               ("A11", "haru", "haru", "asst_fight_a11", "left", "RIGHT", "D11")]:
        out.append({"since": "1.4", "id": sid, "who": who, "key": key, "title": T["title"][lang], "facing": face,
                    "grid": [2, 4], "n": 8, "seg": {"dodge_back": [1, 4], "dodge_duck": [5, 8]}, "mirrors": mir,
                    "regen": None, "use": T["use"][lang],
                    "sheet": f"images/_sheets/motion/{sid}_{CH[ch]['who']}.png", "frames": [],
                    "prompt_en": prompt(ch, face, back)})
    return out

# 받은 그림: specials/cut_sheet_v2.py 결과(dodge_v14_cut.json)와 프레임 파일이 있으면 planned → sheets
CUT_PATH = os.path.join(ROOT, "specs/motions/dodge_v14_cut.json")
CUT = json.load(open(CUT_PATH, encoding="utf-8")) if os.path.exists(CUT_PATH) else {}
RECEIVED = {sid for sid, c in CUT.items() if all(os.path.exists(os.path.join(ROOT, f)) for f in c["frames"])}

def as_sheet(p):
    c = CUT[p["id"]]
    order = ["since", "id", "who", "key", "title", "facing", "grid", "n", "frame_size", "ground_y", "ref_frame", "seg", "mirrors", "regen", "use", "sheet", "frames", "prompt_en"]
    q = {**p, "frame_size": c["frame_size"], "ground_y": c["ground_y"], "ref_frame": c["ref_frame"], "frames": c["frames"],
         "regen": None}
    return {k: q[k] for k in order if k in q}

def split(entries):
    sheets = [as_sheet(p) for p in entries if p["id"] in RECEIVED]
    planned = [p for p in entries if p["id"] not in RECEIVED]
    return sheets, planned

# 1) motions.json
_s, _p = split(planned_entries("ko"))
MJ["sheets"] = [s for s in MJ["sheets"] if s.get("id") not in ("D11", "A11")] + _s
MJ["planned"] = [p for p in MJ.get("planned", []) if p.get("id") not in ("D11", "A11")] + _p
MJ["used_by"] = USED_BY
MJ["source"] = MJ["source"].replace(" · 1.4(예정): 회피 D11·A11 (specs/motions/PROMPTS_v1.4.md)", "")
if "1.4" not in MJ["source"]:
    MJ["source"] += " · 1.4: 2장 — 회피 D11·A11 (specs/motions/PROMPTS_v1.4.md, 자르기 specials/cut_sheet_v2.py)"
with open(MJ_PATH, "w", encoding="utf-8") as f:
    json.dump(MJ, f, ensure_ascii=False, indent=1)

# 2) PROMPTS_v1.4.md
P = {p["id"]: p for p in planned_entries("ko")}
md = f"""# 동작 팩 fight 1.4 — 회피 시트 2장 지침서 (예정)

[PROMPTS_v1.1.md](PROMPTS_v1.1.md)와 **같은 방식**입니다. 새로 더하는 것은 행동 '회피' 하나입니다. 지금 라이브러리에는 잽·가드·피격·점프·돌진은 있지만 회피 전용 동작이 없어서, 공격·방어·회피·스킬 네 가지로 움직이는 화면(markov_player)에서 회피를 그릴 수 없었습니다.

## 시트 목록

| 번호 | 내용 | 첨부할 기존 그림 | 구간 | 보는 쪽 |
|---|---|---|---|---|
| D11 | 박사 · 기본 E · 회피 | `images/_sheets/motion/D1_doc.png`, `D2_doc.png`, `D3_doc.png`, `images/doctor/E13_neutral.png`, `refs/original/doctor_sheet.png` | dodge_back 1–4, dodge_duck 5–8 | 오른쪽 |
| A11 | 하루 · 기본 E · 회피 | `images/_sheets/motion/A1_asst.png`, `A2_asst.png`, `A3_asst.png`, `images/haru/E13_neutral.png`, `refs/original/haru_sheet.png` | dodge_back 1–4, dodge_duck 5–8 | 왼쪽 |

급하면 **A11 → D11** 순서로 주세요(markov_player에서는 하루의 회피가 먼저 쓰입니다).

## 넣는 법 (매번)
- 첨부: 위 표의 그림. **보는 쪽이 맞는 시트만** 넣습니다(박사는 오른쪽, 하루는 왼쪽을 보는 시트).
- 한국어 한 줄을 앞에 붙임: *"첨부한 캐릭터와 똑같은 얼굴·색·비율로, 아래 영어 프롬프트대로 그려 줘. 방향이 가장 중요해."*
- 비율 16:9, 가장 큰 해상도
- 받은 뒤 확인
  - 8칸 모두 박사는 오른쪽, 하루는 왼쪽을 보는지 (뒤로 피할 때도 몸만 물러나고 얼굴은 상대 쪽)
  - 1줄 3번 칸에서 두 발이 바닥에서 조금 떠 있는지, 4번 칸에서 처음 자리보다 뒤에 서 있는지
  - 2줄 2·3번 칸의 머리 높이가 서 있을 때보다 확실히 낮은지
  - 배경이 단색 회색인지, 글자·효과선·잔상이 없는지
- 파일 이름: `D11_doc.png`, `A11_asst.png`

---

### D11 · 박사 · 기본 E · 회피
- 첨부: D1_doc.png, D2_doc.png, D3_doc.png, doctor E13_neutral.png, doctor_sheet.png
- 구간: 뒤로 피하기 1–4 (상대는 오른쪽, 몸은 왼쪽으로 물러남) · 숙여 피하기 5–8

```
{P['D11']['prompt_en']}
```

---

### A11 · 하루 · 기본 E · 회피
- 첨부: A1_asst.png, A2_asst.png, A3_asst.png, haru E13_neutral.png, haru_sheet.png
- 구간: 뒤로 피하기 1–4 (상대는 왼쪽, 몸은 오른쪽으로 물러남) · 숙여 피하기 5–8

```
{P['A11']['prompt_en']}
```

---

## 받은 뒤 하는 일
1. `images/_sheets/motion/D11_doc.png`·`A11_asst.png`로 저장하고, 칸을 잘라 회색 배경을 지운 프레임을 `images/motions/doctor/`·`haru/`에 넣습니다(`specials/cut_sheet.py`와 같은 방식, 발 기준선 공통).
2. `motions.json`의 planned에서 D11·A11을 sheets로 옮기고 frames·frame_size·ground_y·ref_frame을 채웁니다. 7개 언어판 갤러리를 다시 만듭니다.
3. markov_player: 조수 행동 '회피'에 A11 1–4(뒤로 피하기)를, 박사가 회피를 예측했을 때의 대응에 D11을 씁니다. used_by의 status를 live로 바꿉니다.

## 시아·모아로 넓히기 (선택)
같은 배열로 S16(시아, 오른쪽, D11 대응)·M17(모아, 왼쪽, A11 대응)을 만들 수 있습니다. 프롬프트는 위 문장에서 캐릭터 외형 부분만 `motions.json`의 characters.sia / characters.moa 묘사로 바꿉니다.
"""
open(os.path.join(ROOT, "specs/motions/PROMPTS_v1.4.md"), "w", encoding="utf-8").write(md)

# 3) motions*.html 7개 언어판
CSS = ("<style id=\"usedby-css\">.ub-sec{padding:28px 0 8px;border-bottom:1px solid var(--line)}.ub-sec h2{margin:0 0 4px;font-size:24px}"
       ".ub-lede{color:var(--mute);margin:0 0 14px;max-width:820px}.ub-list{list-style:none;margin:0;padding:0;display:grid;gap:10px}"
       ".ub-item{border:1px solid var(--line);border-radius:10px;padding:12px 14px}.ub-item h3{margin:0 0 4px;font-size:17px}"
       ".ub-item p{margin:4px 0}.ub-tag{display:inline-block;font-size:12px;border:1px solid var(--line);border-radius:99px;padding:1px 8px;margin:2px 4px 2px 0}"
       ".ub-tag.pl{border-style:dashed}</style>")

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def section(lang):
    items = []
    for u in USED_BY:
        pend = {"A11", "D11"} - RECEIVED
        tags = "".join(f'<span class="ub-tag{" pl" if sid in pend else ""}">{sid} · {esc(seg)}{" · " + T["planned"][lang] if sid in pend else ""}</span>'
                       for sid, seg in u["uses"])
        st = f' <span class="ub-tag pl">{T["planned"][lang]}</span>' if u["status"] == "planned" else ""
        items.append(f'<li class="ub-item"><h3><a href="{u["url"]}">{esc(u["title"][lang])}</a>{st}</h3>'
                     f'<p>{esc(u["note"][lang])}</p><p>{T["uses"][lang]}: {tags}</p>'
                     f'<p><a href="{u["repo"]}">{T["repo"][lang]}</a> · <code>{u["id"]}</code></p></li>')
    return (f'<!-- usedby:section --><section id="used-by" class="ub-sec">{CSS}<h2>{T["h2"][lang]}</h2>'
            f'<p class="ub-lede">{T["lede"][lang]}</p><ul class="ub-list">{"".join(items)}</ul></section><!-- /usedby:section -->')

for lang, fn in FILES.items():
    path = os.path.join(ROOT, fn)
    t = open(path, encoding="utf-8").read()
    m = re.search(r'(<script type="application/json" id="data">)(.*?)(</script>)', t, re.S)
    data = json.loads(m.group(2))
    _s, _p = split(planned_entries(lang))
    data["sheets"] = [s for s in data["sheets"] if s.get("id") not in ("D11", "A11")] + _s
    data["planned"] = [p for p in data.get("planned", []) if p.get("id") not in ("D11", "A11")] + _p
    data["used_by"] = [{**{k: v for k, v in u.items() if k not in ("title", "note")}, "title": u["title"][lang], "note": u["note"][lang]} for u in USED_BY]
    t = t[:m.start(2)] + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + t[m.end(2):]
    # 섹션: 갤러리(main) 뒤, 지식 색인 앞
    t = re.sub(r"<!-- usedby:section -->.*?<!-- /usedby:section -->", "", t, flags=re.S)
    i = t.index("<!-- lab-kg:body -->")
    t = t[:i] + section(lang) + " " + t[i:]
    # 머리말 바로가기
    t = re.sub(r' · <a href="#used-by" data-ub>[^<]*</a>', "", t)
    t = re.sub(r'(<p class="links">.*?)(</p></header>)', lambda mm: mm.group(1) + f' · <a href="#used-by" data-ub>{T["link"][lang]}</a>' + mm.group(2), t, count=1, flags=re.S)
    # 머리말: 시트·프레임 수, 1.4 회피 한 줄
    ns, nf = len(data["sheets"]), sum(len(s.get("frames", [])) or s.get("n", 0) for s in data["sheets"])
    i = t.index('class="lede"'); j = t.index("</p>", i)
    lede = t[i:j]
    lede = re.sub(r"(?<!\d)6[57](?!\d)", str(ns), lede, count=1)
    lede = re.sub(r"(?<!\d)5(12|28)(?!\d)", str(nf), lede, count=1)
    lede = re.sub(r' <span data-v14>.*?</span>', "", lede)
    if RECEIVED:
        lede += f' <span data-v14>{T["v14"][lang]}</span>'
    t = t[:i] + lede + t[j:]
    open(path, "w", encoding="utf-8").write(t)
    print(fn, "sheets", ns, "frames", nf, "planned", len(data["planned"]), "used_by", len(data["used_by"]))
