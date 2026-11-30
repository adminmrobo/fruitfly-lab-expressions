"""trademark.json 만들기 — 상표 시안 v2(1차)와 최종 출원 후보의 설정값·프롬프트·검수 메모.

실행: python3 specs/trademark/tools/make_trademark.py  (저장소 루트에서)
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "specs/trademark/trademark.json"

# ---------- 최종 (출원용) ----------
COMMON_F = ("Trademark registration artwork. Plain pure white background, no floor, no shadow, "
            "no frame unless specified. Flat colors only, no gradients, no shading, no texture. "
            "Clean uniform outline. Simple enough to stay recognizable at 48x48 pixels. Centered "
            "with generous margin. No text, no letters, no logo type, no watermark. Original design "
            "that does not resemble any existing mascot, emoticon character or famous cartoon character.")
NEG_F = ("text, letters, watermark, gradient, 3D render, photorealistic, background scenery, props, "
         "dynamic pose, dot eyes, animal ears, round ears, spiral buns, extra characters")
HARU_F = ("Haru, a cheerful young lab assistant girl, super-deformed full body about 2 to 2.5 heads tall, "
          "standing straight facing forward, arms relaxed at her sides, small gentle smile. Long straight "
          "pink hair to the waist with one thick navy blue streak running straight down the exact center of "
          "her bangs to between the eyes. Two small hair buns, about half the size of her eyes-to-chin height, "
          "sitting high on top of the head close to the center, drawn as wrapped hair with two or three strand "
          "lines, clearly hair and never like round ears. A tiny ahoge. Big bright blue eyes with a white "
          "highlight, light peach skin. Lavender hoodie with white drawstrings, open white lab coat reaching "
          "the knees, rolled-up jeans, lavender sneakers.")
DUO_F = ("A super-deformed full-body pair of two intern girls standing side by side as one set, about 2 to 2.5 "
         "heads tall, both facing forward with bodies turned slightly toward each other, arms relaxed, close "
         "together but not overlapping. Left: Sia, calm, long jet-black straight hair to the waist, side-swept "
         "bangs, two thin strands framing her face, no hair accessory, calm grey half-lidded eyes, small silver "
         "drop earrings, long-sleeved charcoal maid dress with a white high collar and a large grey ribbon at the "
         "neck, white apron, black flat shoes. Right: Moa, slightly shorter, cheerful smile, ash-beige "
         "waist-length hair with soft wavy ends and neat bangs, white frilly maid headband, small white ribbon "
         "above her left ear, big round amber eyes, light blush, white shirt with a clearly checked red-and-navy "
         "plaid ribbon tie, camel knit cardigan, white apron, black skirt, brown loafers. Frills on aprons, "
         "headband and cuffs are few and large so the outfits read at small size.")
SHIP_F = ("A logo symbol of a small research ship seen from the side: a navy hull, a lavender laboratory cabin "
          "on the deck, and a glass laboratory flask with pink liquid standing on top of the cabin like a funnel, "
          "with two or three tiny bubbles rising from the flask. Simple wave lines under the hull. Maximum 5 colors.")

FINAL = [
  # id, target, base, variant_ko, role_ko, variant_en, review
  ("H-1","haru",HARU_F,"컬러 굵은 외곽선","기본 출원본","Rendered with a thick dark navy outline and the exact flat palette above.",
   "번이 1차보다 작아지고 묶은 결이 보임. 남색 줄이 정가운데에서 살짝 왼쪽. 48px 판독 양호."),
  ("H-2","haru",HARU_F,"흑백 선화","색 무관 출원본 (범위 가장 넓음)","Rendered as pure black-and-white line art: black outlines, the center bang streak and pupils filled solid black, everything else white. No grey.",
   "흑백에서는 번이 여전히 둥근 귀처럼 읽힐 여지가 있음 — 벡터로 다시 그릴 때 번을 더 작게·결 선을 더 분명하게."),
  ("H-3","haru",HARU_F,"2도 스탬프형","인쇄·굿즈 대응","Rendered in only two colors, navy #1E2F5C and pink #E9909A, on white: navy for outlines, the center streak, eyes and jeans; pink for the hair; everything else white. Bold and stamp-like.",
   "후드티가 흰색이 아니라 분홍으로 칠해짐(지시와 다름). 2도 원칙은 지킴."),
  ("H-4","haru",HARU_F,"픽셀 컬러","사이트 화풍 연계","Rendered as 16-bit SNES-era pixel art, about 40 pixels tall, crisp pixels, dark outline, the exact palette above, keeping the small buns, the centered navy streak and the white lab coat readable.",
   "번·남색 줄·흰 가운 모두 읽힘. 사이트용으로 무난."),
  ("D-1","sia_moa",DUO_F,"컬러 굵은 외곽선","기본 출원본","Rendered with a thick dark outline and the exact flat palette above.",
   "배치·키 차이 맞음. 모아 리본 타이의 체크가 작은 크기에서 단색 자주로 뭉침."),
  ("D-2","sia_moa",DUO_F,"흑백 선화","색 무관 출원본 (범위 가장 넓음)","Rendered as pure black-and-white line art. Sia's hair and dress filled solid black, Moa's hair white with outline only, aprons white, Moa's tie as a simple black-and-white check. No grey.",
   "흑·백 대비로 두 사람이 가장 또렷이 갈림. 체크 타이 살아 있음."),
  ("D-3","sia_moa",DUO_F,"최소 단순화판","작은 크기 대응","Rendered even simpler: hair as solid shapes with one or two strand lines, aprons as plain shapes with a single scalloped edge, no buttons or small details, faces kept to eyes, eyebrows and mouth. Thick outline, flat palette above.",
   "D-1과 차이가 크지 않음(카디건 단추·프릴이 일부 남음)."),
  ("D-4","sia_moa",DUO_F,"픽셀 컬러","사이트 화풍 연계","Rendered as 16-bit SNES-era pixel art, each girl about 38 pixels tall, crisp pixels, dark outline, the exact palette above, keeping Sia's black hair and grey ribbon and Moa's frilly headband and checked tie readable.",
   "머리띠·회색 리본 읽힘. 픽셀 크기가 고르지 않은 곳이 있음."),
  ("A-1","ahnboat",SHIP_F,"픽셀판","사이트 화풍","Rendered as 16-bit SNES-era pixel art on a small grid, about 28 by 20 pixels upscaled, crisp pixels, pink square windows on the cabin.",
   "배+플라스크로 바로 읽힘. 선체 창·물결 하늘색이 더해져 5색을 조금 넘음."),
  ("A-2","ahnboat",SHIP_F,"플랫 벡터판","기본 출원본","Rendered as a minimal flat geometric vector emblem with a bold uniform navy outline, round pink portholes on the cabin.",
   "굴뚝이 하나 더 그려짐(플라스크와 역할 겹침). 32px에서도 읽힘."),
  ("A-3","ahnboat",SHIP_F,"원형 배지판","배지·스티커","Placed inside a circular badge: a thick navy outer ring with a thin pink inner ring, the ship centered on two wave lines, balanced white space.",
   "고리 두 겹과 여백 균형 좋음. 32px에서 배가 작아짐."),
  ("A-4","ahnboat",SHIP_F,"흑백 모노라인판","색 무관 출원본","Rendered as a single-weight black monoline icon on white, black only, no fills except the flask liquid as a solid black area.",
   "지시대로 플라스크 액체만 채움. 선이 가늘어 32px에서 흐려짐."),
]

# ---------- 1차 v2 ----------
COMMON_V2 = ("Character trademark design sheet style. Single full-body figure (or the specified pair) standing in a "
             "neutral front-facing pose, arms relaxed at the sides. Super-deformed proportions, about 2 to 2.5 heads "
             "tall, big head, small simple body. Plain pure white background, no floor, no shadow. Flat colors only, "
             "maximum 6 colors per character, no gradients, no shading, no texture. Clean uniform outline. Simple "
             "enough to stay recognizable at 48x48 pixels. No text, no letters, no logo, no watermark. Original "
             "character design that does not resemble any existing mascot, emoticon character or famous cartoon character.")
NEG_V2 = ("text, letters, watermark, gradient, 3D render, photorealistic, background scenery, props, dynamic pose, "
          "dot eyes, animal ears, mouse ears, round ears, extra characters")
HARU_V2 = ("A super-deformed full-body mascot of Haru, a cheerful young lab assistant girl, standing straight and facing "
           "forward with a small gentle smile. Long straight pink hair reaching her waist with one thick navy blue streak "
           "down the center of her bangs, two small round hair buns placed high on top of the head with a visible curl "
           "line so they read clearly as hair buns, a tiny ahoge, big bright blue eyes with a white highlight, light peach "
           "skin. Lavender hoodie with white drawstrings, an open white lab coat reaching the knees, rolled-up jeans, "
           "lavender sneakers. Thick dark navy outline.")
DUO_V2 = ("A super-deformed full-body mascot pair of two intern girls standing side by side as a set, both facing forward "
          "with their bodies turned slightly toward each other. Left: Sia, calm and quiet, long jet-black straight hair to "
          "the waist with side-swept bangs and two thin strands framing her face, no hair accessory, calm grey half-lidded "
          "eyes, small silver drop earrings, long-sleeved charcoal maid dress with a white high collar, a large grey ribbon "
          "at the neck, an ankle-length white frilled apron, black flat shoes. Right: Moa, slightly shorter, cheerful smile, "
          "waist-length ash-beige hair with soft wavy ends and neat straight bangs, a white frilly maid headband, a small "
          "white ribbon above her left ear, big round amber eyes, light blush, white shirt with a red-and-navy plaid ribbon "
          "tie, camel knit cardigan, white frilled apron, black skirt, brown loafers. Thick dark outline, the two figures "
          "close together but not overlapping.")
V2 = [
  ("1-A","TM1A_bold","haru","굵은 외곽선판","기본 출원 후보",HARU_V2,
   "번이 소용돌이 모양 원으로 그려져 귀처럼 보임 → 최종에서 '작은 번·소용돌이 금지'로 고침. 머리 아래쪽 그러데이션."),
  ("1-B","TM1B_soft","haru","연한 선판","비교용","Same Haru full-body mascot, same pose and colors, but with thin soft outlines in a slightly darker tone of each fill color instead of a heavy black line. Light, airy look.",
   "선이 연해 48px에서 윤곽이 약함."),
  ("1-C","TM1C_bw","haru","흑백판","색 무관 출원 후보","Same Haru full-body mascot as pure black-and-white line art: black outlines, the navy bang streak and eyes filled solid black, everything else white. Stencil-like clarity, no grey.",
   "번이 둥근 귀로 가장 강하게 읽힘 — 출원본 부적합."),
  ("1-D","TM1D_pixel","haru","픽셀판","사이트 화풍","Same Haru full-body mascot as 16-bit SNES-era pixel art, about 32 pixels tall, crisp pixels, dark outline, keep the two buns, the navy center streak and the white lab coat readable.",
   "픽셀판으로는 무난."),
  ("2-A","TM2A_bold","sia_moa","굵은 외곽선판","기본 출원 후보",DUO_V2,
   "배치·키 차이 맞음. 몸을 안쪽으로 돌린 정도는 약함."),
  ("2-B","TM2B_soft","sia_moa","연한 선판","비교용","Same Sia and Moa pair, same pose, positions and colors, with thin soft outlines in a darker tone of each fill color instead of a heavy line.",
   "2-A와 거의 같음."),
  ("2-C","TM2C_bw","sia_moa","흑백판","색 무관 출원 후보","Same Sia and Moa pair as pure black-and-white line art. Sia's hair and dress filled solid black, Moa's hair left white with outline only, all aprons white. Black outlines, no grey, stencil-like clarity.",
   "흑백 대비 좋음 → 최종 D-2로 이어짐."),
  ("2-D","TM2D_pixel","sia_moa","픽셀판","사이트 화풍","Same Sia and Moa pair as 16-bit SNES-era pixel art, each about 30 pixels tall, standing side by side, crisp pixels, dark outline, keep Sia's black hair and grey ribbon and Moa's frilly headband and plaid tie readable.",
   "무난."),
  ("2-E","TM2E_pair","sia_moa","짝 강조판","선택 · 비교용","Same Sia and Moa pair in the same front-facing standing pose, but Moa lightly holding Sia's sleeve with one hand, both with their basic expressions. Everything else identical.",
   "세트 인상은 강하지만 손 동작이 들어가 기본형에서 벗어남."),
]

def main():
    items = []
    for i, (cid, who, base, vko, role, ven, rev) in enumerate(FINAL):
        mini = 32 if who == "ahnboat" else 48
        items.append(dict(id=cid, round="final", who=who, variant_ko=vko, role_ko=role,
            file=f"images/trademark/final/{who}/{cid}.webp", mini=f"images/trademark/final/{who}/{cid}_{mini}.png",
            mini_px=mini, original=f"images/_sheets/trademark/final/{cid}.png",
            prompt_en=base + "\n\n" + ven + "\n\n" + COMMON_F, negative_en=NEG_F, review_ko=rev, status="generated"))
    for cid, slug, who, vko, role, body, rev in V2:
        items.append(dict(id=cid, round="v2", who=who, variant_ko=vko, role_ko=role,
            file=f"images/trademark/v2/{who}/{slug}.webp", mini=f"images/trademark/v2/{who}/{slug}_48.png",
            mini_px=48, original=f"images/_sheets/trademark/v2/{slug}.png",
            prompt_en=body + "\n\n" + COMMON_V2, negative_en=NEG_V2, review_ko=rev, status="generated"))
    data = dict(
        vector="trademark", version="1.1", date="2026-11-30",
        note="상표 출원용 시안. 결과는 시안이며, 고른 안은 사람이 벡터로 다시 그린 뒤 KIPRIS 선행 조사를 거쳐 출원한다.",
        rounds=[dict(id="final", ko="최종 출원 후보", count=12, doc="specs/trademark/PROMPTS_final.md"),
                dict(id="v2", ko="1차 시안 v2 (전신 SD 기본형)", count=9, doc="specs/trademark/PROMPTS_v2.md")],
        targets={
            "haru": dict(ko="조수 하루", mark="도형 단독 (이름 없음)", cls="41류", fixed_ko="정수리 가까이 작은 번 2개(묶은 결, 소용돌이·귀 모양 금지), 분홍 생머리 + 앞머리 정가운데 굵은 남색 줄, 바보털, 파란 눈, 라벤더 후드티, 열린 흰 랩코트, 롤업 청바지, 라벤더 스니커즈, 안경 없음",
                         palette=["#E9909A","#1E2F5C","#A99AC8","#F6D3B8","#3C6FD1","#FFFFFF"]),
            "sia_moa": dict(ko="시아모아 (항상 세트)", mark="도형 단독, 듀오 1건", cls="41류", fixed_ko="시아 왼쪽·모아 오른쪽, 몸을 살짝 안쪽으로, 모아가 조금 작음, 가깝되 겹치지 않음. 시아: 흑발·회색 눈·은 귀걸이·차콜 메이드 원피스·회색 리본. 모아: 애쉬 베이지 웨이브·흰 프릴 머리띠·왼쪽 귀 위 흰 리본·호박색 눈·빨강·남색 체크 타이·카멜 카디건",
                         palette=["#1E1B22","#34363F","#8C8C94","#F4F2EE","#7A7680","#D8C09A","#D4B48A","#A8323C","#2C3A66","#B07A3E"]),
            "ahnboat": dict(ko="AHNBOAT 연구선 심볼", mark="심볼 (+ AHNBOAT 문자는 사람이 결합)", cls="41류", fixed_ko="이름은 보트, 뜻은 연구실. 남색 선체 + 라벤더 연구동 + 굴뚝 자리의 분홍 액체 플라스크와 거품. 글자는 넣지 않고 고른 심볼 옆에 AHNBOAT(붙여 쓰기, LAB 없음)를 사람이 결합",
                         palette=["#1E2F5C","#E9909A","#A99AC8","#FFFFFF","#6E96D2"]),
        },
        checklist_ko=["48×48(로고는 32×32)로 줄여도 알아볼 수 있는가",
            "하루: 번이 작고 묶은 머리로 보이는가, 남색 줄이 정가운데인가",
            "시아모아: 시아 왼쪽·모아 오른쪽, 모아 체크 타이, 프릴이 단순한가",
            "로고: '배 + 플라스크'로 읽히는가, 글자가 들어가지 않았는가",
            "흑백판에서도 형태가 무너지지 않는가",
            "점 눈·둥근 귀 등 기존 유명 캐릭터가 떠오르지 않는가"],
        next_ko=["대상별로 컬러 기본 출원본 1개와 흑백 출원본 1개 중 결정 (흑백 1건이 범위는 가장 넓음)",
            "사람이 벡터로 다시 그리기, 로고는 AHNBOAT 문자 결합",
            "KIPRIS 도형 검색 선행 조사 (소녀 전신·메이드 복장·선박·실험 기구 계열 비엔나 코드)",
            "출원: 조수 하루 → 시아모아 → AHNBOAT 순서, 모두 41류, 개인 명의"],
        items=items)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", OUT, len(items), "items")

if __name__ == "__main__":
    main()
