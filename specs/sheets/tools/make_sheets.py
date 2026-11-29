"""설정 시트 벡터(sheets v1.0) — sheets.json · PROMPTS.md · 요청문 묶음 생성.

실행: python3 specs/sheets/tools/make_sheets.py   (저장소 루트에서)
"""
import json, os, zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "specs", "sheets")
VERSION, DATE = "1.0", "2026-11-30"
BASE_URL = "https://adminmrobo.github.io/fruitfly-lab-expressions/"

NO_TEXT = ("no readable text anywhere, every section title bar, caption tag and name strip is left blank as an empty pale bar, "
           "no letters, no words, no numbers, no logo, no watermark")
SAME = "the same single character in every section, identical face, hair and outfit colors as the reference image"

# ── 캐릭터 ────────────────────────────────────────────────
CH = {
 "haru": dict(ko="하루", he="she",
   core="Haru, an adult woman in her twenties with a cute anime look, lab assistant, long straight pink hair with navy blue streaks including a thick navy streak down the center of the bangs, two round messy hair buns on top of the head, a small ahoge, big bright blue eyes, light peach skin, wearing a lavender hoodie with white drawstrings over a white t-shirt, under an open white knee-length lab coat, rolled-up jeans and lavender sneakers",
   photo="long straight pink wig with navy streaks and a thick navy streak down the center of the bangs, two round hair buns on top, light blue colored contact lenses, lavender hoodie with white drawstrings, white t-shirt, open white knee-length lab coat, rolled-up jeans, lavender sneakers",
   casual="simple everyday clothes in lavender, navy and white",
   palette="pink, navy, lavender, white, peach",
   gesture="holding a clipboard against her chest",
   keep="분홍+남색 줄 투톤 긴 머리, 정수리 번 2개, 앞머리 가운데 남색 줄, 바보털, 파란 눈",
   neg="short hair, missing hair buns, missing navy streak, different eye color, glasses, twin tails",
   attach=["refs/original/haru_sheet.png", "images/haru/E13_neutral.png", "images/haru/E01_joy.png"],
   card=dict(ko="라벤더 A라인 티 드레스 + 남색 테두리 칼라 + 흰 벨트 + 남색 메리제인 구두, 분홍 스위트피 꽃병",
     en="a knee-length lavender A-line tea dress with short puffed sleeves and a navy-trimmed round collar, a white belt, white short gloves, navy Mary Jane low heels, a small white pearl hair pin beside one bun",
     room="a vase of pink sweet peas tied with a navy ribbon")),
 "sia": dict(ko="시아", he="she",
   core="Sia, a calm adult woman in her twenties with an anime look, maid intern in a research lab, long straight jet-black hair reaching the waist with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with puffed shoulders and white lace cuffs, white high collar with a large soft gray bow, long white frilled apron, no headdress, no glasses",
   photo="long straight jet-black hair with side-swept bangs, small silver drop earrings, long-sleeved charcoal-black dress with puffed shoulders and white lace cuffs, white high collar with a large soft gray bow, long white frilled apron, no headdress",
   casual="simple everyday clothes in charcoal, gray and white",
   palette="black, charcoal, gray, white, silver",
   gesture="hands folded neatly in front of her apron",
   keep="허리까지 오는 흑발 생머리, 회색 눈, 은 귀걸이, 머리 장식 없음",
   neg="headdress, maid headband, glasses, colored hair, blonde hair, brown hair, hair accessories",
   attach=["refs/original/sia_vector_base.png", "refs/original/sia_E13_1024.png"],
   card=dict(ko="숯색 울 코트 드레스 + 목의 회색 리본 + 검은 장갑 + 은 귀걸이, 흰 백합 꽃병",
     en="a long-sleeved charcoal wool coat dress reaching below the knee with a fitted waist, flared skirt and covered buttons, a soft gray bow at the collar, black short gloves, small silver drop earrings, black low-heeled pumps, no hat, no headdress",
     room="a vase of white lilies tied with a gray ribbon")),
 "moa": dict(ko="모아", he="she",
   core="Moa, a gentle cheerful adult woman in her twenties with an anime look, maid intern in a research lab, long ash-beige hair reaching the waist with soft wavy ends and neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan with ribbed cuffs, white frilled apron with ruffled shoulder straps, black skirt, no glasses",
   photo="long ash-beige wavy wig with neat bangs, white frilled headband with a thin white ribbon over the left ear, amber-brown colored contact lenses, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron with ruffled shoulder straps, black skirt",
   casual="simple everyday clothes in camel, cream and navy",
   palette="ash beige, camel, cream, red, navy",
   gesture="holding a small brown notebook",
   keep="애쉬 베이지 긴 웨이브 머리, 흰 프릴 머리띠 + 왼쪽 귀 위 흰 리본, 호박색 눈",
   neg="missing white frill headband, ribbon on the right side, glasses, short hair, blonde hair",
   attach=["refs/original/moa_vector_base.png", "refs/original/moa_E13_1024.png"],
   card=dict(ko="크림 블라우스 + 빨강·남색 체크 리본 + 카멜 카디건 + 체크 플레어 미디 치마, 노란 튤립 꽃병",
     en="a cream blouse with a red and navy plaid ribbon tie, a cropped camel knit cardigan, a red and navy plaid flared midi skirt below the knee, a camel leather handbag held in front with both hands, brown low-heeled Mary Jane shoes, keeping the white frilled headband with the thin white ribbon over the left ear",
     room="a vase of yellow tulips tied with a red ribbon")),
 "doctor": dict(ko="박사", he="he",
   core="the Professor, an adult man in his late twenties with normal adult proportions about seven heads tall, dark charcoal spiky hair with a single white streak at the front and a small low ponytail at the back, very thick bold black eyebrows, teal-framed rectangular glasses, small dark eyes, light peach skin, white lab coat over a black vest, white shirt, black tie, black slacks and black shoes",
   photo="dark charcoal spiky hair with a single white streak at the front and a small low ponytail, thick black eyebrows, teal-framed rectangular glasses, white lab coat over a black vest, white shirt, black tie, black slacks, black shoes",
   chibi="the Professor, a chibi male scientist with a big head, dark charcoal spiky hair with a white streak at the front, a small low ponytail at the back, very thick bold black eyebrows, teal-framed rectangular glasses, light peach skin, white lab coat over a black vest, black tie and black slacks",
   casual="simple everyday clothes in charcoal, white and teal",
   palette="charcoal, white, black, teal, peach",
   gesture="pushing up his teal glasses with one finger",
   keep="숯색 뾰족 머리 + 앞머리 흰 줄 + 작은 꽁지머리, 굵은 눈썹, 청록 사각 안경",
   neg="missing glasses, round glasses, missing white streak, beard, mustache, elderly man",
   attach=["refs/original/doctor_sheet.png", "images/doctor/E13_neutral.png"],
   card=dict(ko="숯색 1950년대풍 스리피스 정장 + 검은 넥타이 + 회색 중절모를 손에, 파란 수국 꽃병",
     en="a 1950s-inspired charcoal three-piece suit with a white shirt and a black tie, a teal pocket square, black oxford shoes, holding a gray felt hat at his side, teal-framed rectangular glasses kept on",
     room="a vase of blue hydrangeas tied with a teal ribbon")),
 "jupanbot": dict(ko="주판봇", he="it",
   core="AbaBot, a friendly retro computer robot shaped like a rounded beige box CRT monitor with thick clean dark brown outlines, a large dark green screen face showing eyes and mouth made only of mint-green pixel blocks, a short square antenna base with a thin rod topped by one small reddish-brown abacus bead, gray segmented arms with round gray mitten hands, no legs, two dark gray caterpillar tracks underneath",
   casual="", palette="beige, dark green, mint, gray, reddish brown",
   gesture="holding a small wooden abacus with reddish-brown beads",
   keep="베이지 CRT 상자 몸체, 초록 화면 얼굴(민트 픽셀 눈·입), 주판알 안테나, 무한궤도",
   neg="legs, feet, human face, round ball on the antenna, gold coins, dollar sign",
   attach=["refs/original/jupanbot_ref_genspark_v0.png", "images/jupanbot/E13_neutral.png"],
   run="rolling fast on its tracks with speed lines", jump="hopping up with both tracks off the ground and one mitten hand raised",
   sit="resting three-quarter view with its tracks still"),
 "fruitfly": dict(ko="초파리", he="it",
   core="the Fruit Fly, a tiny expressive cartoon fruit fly researcher with a dark charcoal-black segmented insect body, large glossy red compound eyes, a retro dark blue helmet with a yellow-white center stripe and small round side bolts, colorful dangling cables in magenta, purple and blue curving from the back of the helmet, a tiny white lab coat over a black vest, translucent veined wings, six thin black legs with the front pair used like hands",
   casual="", palette="charcoal black, red, dark blue, magenta, white",
   gesture="holding a tiny pipette with its front legs",
   keep="검은 몸, 빨간 겹눈, 남색 레트로 헬멧 + 색 케이블, 작은 흰 가운",
   neg="human body, human face, missing helmet, blue eyes, mosquito, bee",
   attach=["refs/original/fruitfly_sprites_6.png", "images/fruitfly/E13_neutral.png"],
   run="flying fast with motion lines behind the wings", jump="leaping up with wings spread wide and front legs raised",
   sit="perched three-quarter view on a test tube rack"),
}
HUMANS = ["haru", "sia", "moa", "doctor"]
ALL = ["haru", "sia", "moa", "doctor", "jupanbot", "fruitfly"]

COMMON_NEG = ("text, letters, words, numbers, captions, labels, name, watermark, logo, signature, school uniform, sailor collar, "
              "revealing clothes, cleavage, childlike body, copy of an existing anime character, famous character design, "
              "extra fingers, deformed hands, extra limbs, three arms, different person in each section, inconsistent character, off-model")

RENDER = {
 "vector": dict(ko="벡터판", en="clean flat vector anime illustration, crisp even-width dark outlines, flat fill colors with at most one soft shade tone per color, no gradients, no pixel art",
                neg="pixel art, dithering, photorealistic, 3D render, painterly texture"),
 "3d": dict(ko="3D판", en="stylized 3D animated-film character render, soft studio lighting, smooth shading, rounded friendly forms, the same character design translated faithfully into 3D",
            neg="pixel art, flat 2D illustration, photorealistic photo, uncanny realistic skin pores"),
 "photo": dict(ko="실사 코스프레판", en="photorealistic studio photography of a fictional adult cosplay model dressed as this character, wig and costume matching the design exactly, natural skin texture, soft daylight studio lighting, plain light backdrops; the model is an invented person and does not resemble any real celebrity",
               neg="anime, cartoon, illustration, drawing, 3D render, resemblance to a real celebrity, heavy makeup, revealing costume"),
}

SHEETS = [
 dict(id="S1", ko="기본 설정 시트", slug="ref", ratio="4:5", size="1600×2000",
      what="기본 프로필(빈 카드) · 전신 5각도 · 얼굴 5각도 · 표정 5종 · 머리 3방향 · 이목구비 5 · 피부 2 · 신체 부위 5 · 일상 장면 5",
      who=HUMANS, renders=["vector", "3d", "photo"]),
 dict(id="S2", ko="캐릭터 레퍼런스·턴어라운드", slug="turnaround", ratio="1:1", size="1600×1600",
      what="바디샷 4(전신·반신·앉은 3/4·클로즈업) · 턴어라운드 3(앞·옆·뒤, 키 가이드 점선) · 팔레트 점 · 표정 4 · 포즈 2(달리기·점프)",
      who=ALL, renders=["line"]),
 dict(id="S3", ko="연대별 화풍 4분할", slug="eras", ratio="2:3", size="1200×1800",
      what="같은 바스트업을 80년대·90년대·2000년대·2010년대 작화로 2×2 비교",
      who=ALL, renders=["eras"]),
 dict(id="S4", ko="외출복 프로필 카드", slug="card", ratio="3:4", size="1200×1600",
      what="창가 거실 장면 띠 + 전신(외출복) + 오른쪽 아래 얼굴 인셋 + 왼쪽 세로 이름 자리(비움)",
      who=HUMANS, renders=["card"]),
]

EXPR_MAP = {"S1": "중립 E13 · 옅은 미소 E01 · 진지 E09 · 놀람 E04 · 곤란 E14",
            "S2": "기쁨 E01 · 슬픔 E02 · 화남 E03 · 멍 E23"}


def s1(k, r):
    c = CH[k]; he = c["he"]; R = RENDER[r]
    who = c["photo"] if r == "photo" else c["core"]
    lead = (f"A fictional adult cosplay model wearing: {who}." if r == "photo" else f"Character: {who}.")
    p = ("Vertical 4:5 character reference sheet on a warm off-white background, organized into rounded rectangular sections with thin brown header bars. "
         f"{lead} "
         "Top-left: a basic profile card shown as an empty light panel with blank ruled lines. "
         "Top-right: five full-body standing views in a row on one shared ground line, same height and scale: front, side, back, front three-quarter, rear three-quarter. "
         "Second row left: five head shots: front, 45-degree, side profile, slightly from above, slightly from below. "
         "Second row right: five head-and-shoulders expressions: neutral, gentle smile, serious, surprised, troubled. "
         "Third row: hair details from front, side and back; close-up crops of the eyes, eyebrows, nose, mouth and ear; two skin swatches of the cheek and the back of the hand. "
         "Fourth row: body detail crops of the shoulders, torso, back, legs and hands. "
         f"Bottom row: five everyday scenes of the same character: relaxing in loungewear on a sofa, a casual outfit outdoors, holding a coffee cup in a cafe, working at a laptop in a bright lab, a travel outfit with a backpack in front of mountains"
         + (f"; in these scenes {he} wears {c['casual']} while hair, face and eye color stay unchanged. " if c.get("casual") else ". ")
         + f"Style: {R['en']}. {SAME}, {NO_TEXT}")
    neg = ", ".join([COMMON_NEG, R["neg"], c["neg"]] + (["chibi proportions, big head"] if k == "doctor" else []))
    return p, neg


def s2(k):
    c = CH[k]; he = c["he"]
    core = c.get("chibi", c["core"])
    sit = c.get("sit", "sitting on a stool, three-quarter view")
    run = c.get("run", "running forward with arms swinging")
    jump = c.get("jump", "jumping with one fist raised high")
    p = ("Square character reference page on a cream paper background, clean hand-drawn ink line art with flat soft colors, thin section underlines. "
         f"Character: {core}. "
         f"Top-left section, body shots: full body standing; half body {c['gesture']}; {sit}; a large face close-up. "
         "Top-right section: multi-angle turnaround of the full body, front view, side view and back view at the same scale, with thin dashed horizontal guide lines across all three at the head top, chin, waist, knees and feet. "
         f"A small color palette of five round dots in {c['palette']} near the top center. "
         "Bottom-left section: expression sheet of four head-and-shoulders: happy laughing, sad, angry, blank dazed with dot eyes. "
         f"Bottom-right section: pose sheet of two full-body action poses: {run}; {jump}. "
         f"{SAME}, {NO_TEXT}")
    neg = ", ".join([COMMON_NEG, "pixel art, photorealistic, 3D render, heavy shading", c["neg"]])
    return p, neg


def s3(k):
    c = CH[k]
    p = ("Vertical 2:3 comparison image divided into a 2 by 2 grid with thick black borders; above each panel a blank white label strip. "
         f"All four panels show the exact same bust-up of the same character in the same pose, three-quarter view facing left, a slightly worried soft smile, plain white background. Character: {c['core']}. "
         "Upper left, 1980s anime cel style: smaller eyes with detailed irises, sharp angular jaw and nose, heavy two-tone cel shadows with hard edges, hatching lines on the cheeks, slightly muted film colors. "
         "Upper right, 1990s anime cel style: larger glossy eyes, big shiny hair highlights, bold clean outlines, saturated two-tone cel shading. "
         "Lower left, 2000s digital anime style: big round eyes, crisp thin lines, bright flat colors with simple shadow shapes. "
         "Lower right, 2010s modern anime style: soft lighting, thin delicate lines, pastel palette, gentle blush and subtle gradients in the eyes and hair. "
         f"Keep the same outfit, hair design and colors in all four eras. {NO_TEXT}")
    neg = ", ".join([COMMON_NEG, "pixel art, photorealistic, 3D render, different pose between panels, different outfit between panels", c["neg"]])
    return p, neg


def s4(k):
    c = CH[k]; cd = c["card"]; he = c["he"]
    core = c["core"].split(", wearing")[0].split(", white lab coat")[0].split(", long-sleeved charcoal")[0].split(", white shirt with")[0]
    p = ("Vertical 3:4 character profile card on a soft cream background. "
         f"The upper half holds a rounded rectangle scene of a bright living room: sheer white curtains, a tall window with green trees outside, a beige floor lamp on the left and {cd['room']} on the right. "
         f"In front of it, overlapping the scene, a full-body standing figure of the character in an elegant relaxed pose: {core}, wearing {cd['en']}. "
         f"At the lower right, a rounded rectangle inset of the same character's face and shoulders, smiling gently toward the viewer, on a soft sage green backdrop. "
         "Along the left edge, an empty vertical strip reserved for a name, left completely blank. "
         f"Modest outfit, adult in {'his' if he == 'he' else 'her'} twenties. Style: clean modern anime illustration with soft cel shading and fine lines. The figure and the inset are the same character with the same face, hair and eye color as the reference image; only the outfit changes. {NO_TEXT}")
    neg = ", ".join([COMMON_NEG, "pixel art, photorealistic, 3D render, short skirt, bare shoulders", c["neg"]] + (["chibi proportions, big head"] if k == "doctor" else []))
    return p, neg


def build():
    items = []
    for sh in SHEETS:
        for k in sh["who"]:
            for r in sh["renders"]:
                if sh["id"] == "S1":
                    p, n = s1(k, r); sid = f"SH1_ref_{r}"; rko = RENDER[r]["ko"]
                elif sh["id"] == "S2":
                    p, n = s2(k); sid = "SH2_turnaround"; rko = "펜 선화 + 평면 채색" + (" (꼬마 체형 유지)" if k == "doctor" else "")
                elif sh["id"] == "S3":
                    p, n = s3(k); sid = "SH3_eras"; rko = "80·90·2000·2010년대 애니"
                else:
                    p, n = s4(k); sid = "SH4_card"; rko = "현대 애니풍"
                it = dict(id=f"{k}_{sid}", who=k, sheet=sh["id"], render=r, render_ko=rko,
                          ratio=sh["ratio"], size=sh["size"], file=f"images/sheets/{k}/{sid}.png",
                          attach=CH[k]["attach"], status="planned", prompt_en=p, negative_en=n)
                if sh["id"] == "S4":
                    it["outfit_ko"] = CH[k]["card"]["ko"]
                items.append(it)
    return items


def write_all():
    items = build()
    data = dict(vector="sheets", version=VERSION, date=DATE, applies_to=ALL,
        note="캐릭터 설정 시트 벡터. 한 캐릭터를 여러 각도·표정·부위·화풍·옷으로 한 장에 모아, 다른 연구실 해설에서 캐릭터를 일관되게 그리는 기준 그림으로 쓴다. S1·S4는 사람 모습 식구(하루·시아·모아·박사), S2·S3는 여섯 식구 모두. 미공개 X1~X3는 예고 규칙에 따라 제외.",
        source="참고 양식 그림 8장(2026-11-29)에서 시트의 배치·구획만 빌림: 기본 프로필+전신 5각도+얼굴 각도+표정+머리·이목구비·피부·신체 부위+일상 장면 5종 양식(실사·3D 두 장), 바디샷·턴어라운드·표정·포즈 양식 한 장, 80·90·2000·2010년대 작화 비교 4분할 한 장, 창가 거실+전신+얼굴 인셋+세로 이름의 프로필 카드 4장. 그림 속 인물·캐릭터의 얼굴·머리·의상·이름은 쓰지 않고, 참고 그림은 생성 도구에 첨부하지 않으며 저장소에도 넣지 않음.",
        rules_ko=[
          "모든 식구는 20대 성인으로 그린다. 박사는 S1·S3·S4에서 성인 남성 비율, S2에서는 표정 라이브러리와 같은 꼬마 체형을 유지한다.",
          "그림 안에는 글자·숫자·이름을 넣지 않는다. 구획 제목과 이름은 이 저장소 페이지에서 HTML 글자로 얹는다.",
          "교복 느낌·노출·과장된 체형은 쓰지 않는다. 참고 양식의 학교 교복(80~2010년대 비교)은 각 식구의 정본 의상으로 바꾼다.",
          "실사 코스프레판은 캐릭터를 코스프레한 가상의 성인 모델이다. 실존 인물과 닮으면 다시 만든다.",
          "식구마다 고정값('지킬 것')은 모든 구획에서 그대로 둔다.",
        ],
        sheets=[{k: v for k, v in s.items() if k not in ("who", "renders")} | {"applies_to": s["who"]} for s in SHEETS],
        renders={k: dict(ko=v["ko"], en=v["en"]) for k, v in RENDER.items()},
        expression_map=EXPR_MAP,
        characters={k: dict(ko=CH[k]["ko"], keep=CH[k]["keep"], palette=CH[k]["palette"], attach=CH[k]["attach"]) for k in ALL},
        items=items)
    with open(os.path.join(OUT, "sheets.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    # PROMPTS.md
    L = ["# 캐릭터 설정 시트 · 생성 프롬프트 (Genspark)", "",
         f"작성 {DATE} · 정의: [`README.md`](README.md) · 설정값: [`sheets.json`](sheets.json)", "",
         "## 넣는 법 (매번)",
         "- 앞에 붙일 한국어 한 줄: *\"첨부한 그림의 캐릭터를 같은 얼굴·머리·옷 색으로, 아래 영어 프롬프트대로 설정 시트 한 장으로 그려 줘. 글자·숫자·이름은 넣지 마.\"*",
         "- **참고 양식 그림(다른 인물·작품)은 첨부하지 않습니다.** 배치는 프롬프트 글로만 지시합니다.",
         "- 비율은 각 항목에 적힌 대로, 가장 큰 해상도. 저장 후 `sheets.json`의 `status`를 `generated`로 바꿉니다.",
         "- 구획 제목·이름이 그림에 글자로 찍혀 나오면 다시 생성합니다(페이지에서 HTML로 얹습니다).", ""]
    for it in items:
        c = CH[it["who"]]; sh = next(s for s in SHEETS if s["id"] == it["sheet"])
        L += [f"## {c['ko']} · {it['sheet']} {sh['ko']} · {it['render_ko']} → `{it['file']}`",
              f"- 비율 {it['ratio']} · 첨부: " + " ".join(f"{i+1}) `{a}`" for i, a in enumerate(it["attach"])),
              f"- 구성: {sh['what']}", "", "```", it["prompt_en"], "```", "네거티브:", "```", it["negative_en"], "```", ""]
    with open(os.path.join(OUT, "PROMPTS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))

    # Genspark 요청문: 대화 하나 = 파일 하나
    groups = [("R1_haru", ["haru"]), ("R2_sia", ["sia"]), ("R3_moa", ["moa"]), ("R4_doctor", ["doctor"]),
              ("R5_jupanbot_fruitfly", ["jupanbot", "fruitfly"])]
    rq = os.path.join(OUT, "requests"); os.makedirs(rq, exist_ok=True)
    paths = []
    for name, ks in groups:
        its = [i for i in items if i["who"] in ks]
        att = sorted({a for k in ks for a in CH[k]["attach"]})
        L = [f"# Genspark 요청 {name} — 설정 시트 {len(its)}장", "",
             "새 대화 하나에서 아래 순서대로 한 장씩 요청합니다. 매번 첨부 그림을 다시 넣습니다.", "",
             "## 첨부할 참고 그림 (이 저장소 파일)", *[f"- `{a}` → {BASE_URL}{a}" for a in att], "",
             "## 첫 메시지 앞에 붙일 말",
             "첨부한 그림의 캐릭터를 같은 얼굴·머리·옷 색으로, 아래 영어 프롬프트대로 설정 시트 한 장으로 그려 줘. 글자·숫자·이름은 넣지 마. 한 번에 한 장씩.", ""]
        for n, it in enumerate(its, 1):
            L += [f"## {n}. {CH[it['who']]['ko']} · {it['sheet']} · {it['render_ko']}",
                  f"- 비율 {it['ratio']} · 저장 이름 `{os.path.basename(it['file'])}` (폴더 `images/sheets/{it['who']}/`)",
                  "", "```", it["prompt_en"], "```", "네거티브:", "```", it["negative_en"], "```", ""]
        L += ["## 받은 뒤 확인", "1. 그림 안에 글자·숫자·이름이 없는가", "2. 모든 구획이 같은 캐릭터인가(지킬 것 유지)",
              "3. 손가락·팔 개수가 맞는가", "4. 노출·교복 느낌·어려 보이는 체형이 없는가", "5. 실사판은 실존 인물과 닮지 않았는가"]
        p = os.path.join(rq, f"{name}.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(L))
        paths.append(p)
    z = os.path.join(ROOT, "..", "sheets_image_requests_v1.0.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in paths:
            zf.write(p, os.path.join("sheets_image_requests", os.path.basename(p)))
        zf.write(os.path.join(OUT, "PROMPTS.md"), "sheets_image_requests/PROMPTS_all.md")
    print(len(items), "items;", os.path.abspath(z))


if __name__ == "__main__":
    write_all()
