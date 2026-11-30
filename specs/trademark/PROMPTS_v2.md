# Genspark 상표 시안 요청서 v2 — 전신 SD 기본형 포맷

작성일: 2026-11-30
바뀐 점 (v1 대비)
- 캐릭터 도안은 **전신 SD(2~2.5등신), 정면 기본 자세, 기본 표정, 글자 없음, 흰 배경**으로 통일 (등록 캐릭터 상표의 일반 포맷)
- **시아·모아는 항상 세트** → 두 사람을 한 도안에 담은 **듀오 1건**으로 고정
- 같은 도안을 **굵은 외곽선판 / 연한 선판 / 흑백판**으로 뽑아 비교
- AHNBOAT 연구선 로고는 v1 그대로 (1-A~1-D)

참조 이미지 (v1과 함께 보낸 파일)
- `ref_S1_haru_simple.png` — 하루 단순화 기준
- `ref_sia_original.png`, `ref_moa_original.png` — 시아·모아 원본

---

## 0. 공통 조건 (모든 프롬프트 끝에 붙이기)

```
Character trademark design sheet style. Single full-body figure (or the
specified pair) standing in a neutral front-facing pose, arms relaxed at
the sides. Super-deformed proportions, about 2 to 2.5 heads tall, big
head, small simple body. Plain pure white background, no floor, no
shadow. Flat colors only, maximum 6 colors per character, no gradients,
no shading, no texture. Clean uniform outline. Simple enough to stay
recognizable at 48x48 pixels. No text, no letters, no logo, no watermark.
Original character design that does not resemble any existing mascot,
emoticon character or famous cartoon character.
```

제외어 (negative)
```
text, letters, watermark, gradient, 3D render, photorealistic, background
scenery, props, dynamic pose, dot eyes, animal ears, mouse ears, round
ears, extra characters
```

> 얼굴은 기존 유명 캐릭터처럼 '점 눈 + 작은 입'으로 가지 않게 한다. 각 캐릭터의 눈 색과 머리 고정값이 차별화 포인트다.

---

## 1. 조수하루 — 전신 SD 기본형

**고정값:** 정수리 양쪽 작은 번 2개(귀처럼 보이면 안 됨), 분홍 생머리와 앞머리 가운데 굵은 남색 줄, 작은 바보털, 큰 파란 눈, 라벤더 후드티(흰 끈), 무릎까지 오는 열린 흰 랩코트, 롤업 청바지, 라벤더 스니커즈, 안경 없음
**팔레트:** 분홍 #E9909A · 남색 #1E2F5C · 라벤더 #A99AC8 · 살구 #F6D3B8 · 파란 눈 #3C6FD1 · 흰색

### 1-A. 굵은 외곽선판 (기본 출원 후보)
```
A super-deformed full-body mascot of Haru, a cheerful young lab assistant
girl, standing straight and facing forward with a small gentle smile.
Long straight pink hair reaching her waist with one thick navy blue
streak down the center of her bangs, two small round hair buns placed
high on top of the head with a visible curl line so they read clearly
as hair buns, a tiny ahoge, big bright blue eyes with a white highlight,
light peach skin. Lavender hoodie with white drawstrings, an open white
lab coat reaching the knees, rolled-up jeans, lavender sneakers.
Thick dark navy outline.
```

### 1-B. 연한 선판
```
Same Haru full-body mascot, same pose and colors, but with thin soft
outlines in a slightly darker tone of each fill color instead of a
heavy black line. Light, airy look.
```

### 1-C. 흑백판 (색 무관 출원 후보)
```
Same Haru full-body mascot as pure black-and-white line art: black
outlines, the navy bang streak and eyes filled solid black, everything
else white. Stencil-like clarity, no grey.
```

### 1-D. 픽셀판 (사이트 화풍)
```
Same Haru full-body mascot as 16-bit SNES-era pixel art, about 32 pixels
tall, crisp pixels, dark outline, keep the two buns, the navy center
streak and the white lab coat readable.
```

---

## 2. 시아모아 — 듀오 1건 (항상 세트)

**배치 고정:** 시아 **왼쪽**, 모아 **오른쪽**. 둘 다 정면을 보되 몸을 살짝 안쪽으로 돌려 짝임이 보이게. 모아가 시아보다 조금 작음 (키 비율 시아 0.88 : 모아 0.84). 두 사람 사이 간격은 좁게, 겹치지 않게.
**시아 고정값:** 허리까지 오는 새까만 생머리, 옆으로 흘린 앞머리, 얼굴 옆 가는 머리 두 가닥, 머리 장식 없음, 차분한 회색 눈(살짝 내리뜬 눈매), 작은 은색 드롭 귀걸이, 긴소매 차콜 메이드 원피스, 흰 하이칼라, 목의 큰 회색 리본, 발목까지 오는 흰 프릴 앞치마, 검은 플랫 슈즈, 흰 양말
**모아 고정값:** 허리까지 오는 애쉬 베이지 머리(끝이 살짝 웨이브), 가지런한 앞머리, 흰 프릴 메이드 머리띠, 왼쪽 귀 위 흰 리본 끈, 크고 둥근 호박색 눈, 옅은 홍조, 흰 셔츠, 빨강·남색 체크 리본 타이, 카멜 니트 카디건, 흰 프릴 앞치마, 검은 치마, 갈색 로퍼, 흰 양말
**팔레트:** 흑발 #1E1B22 · 원피스 #34363F · 회색 리본 #8C8C94 · 앞치마 #F4F2EE · 회색 눈 #7A7680 / 베이지 머리 #D8C09A · 카디건 #D4B48A · 체크 빨강 #A8323C · 체크 남색 #2C3A66 · 호박 눈 #B07A3E

### 2-A. 굵은 외곽선판 (기본 출원 후보)
```
A super-deformed full-body mascot pair of two intern girls standing side
by side as a set, both facing forward with their bodies turned slightly
toward each other. Left: Sia, calm and quiet, long jet-black straight
hair to the waist with side-swept bangs and two thin strands framing her
face, no hair accessory, calm grey half-lidded eyes, small silver drop
earrings, long-sleeved charcoal maid dress with a white high collar,
a large grey ribbon at the neck, an ankle-length white frilled apron,
black flat shoes. Right: Moa, slightly shorter, cheerful smile, waist-
length ash-beige hair with soft wavy ends and neat straight bangs, a
white frilly maid headband, a small white ribbon above her left ear,
big round amber eyes, light blush, white shirt with a red-and-navy plaid
ribbon tie, camel knit cardigan, white frilled apron, black skirt, brown
loafers. Thick dark outline, the two figures close together but not
overlapping.
```

### 2-B. 연한 선판
```
Same Sia and Moa pair, same pose, positions and colors, with thin soft
outlines in a darker tone of each fill color instead of a heavy line.
```

### 2-C. 흑백판 (색 무관 출원 후보)
```
Same Sia and Moa pair as pure black-and-white line art. Sia's hair and
dress filled solid black, Moa's hair left white with outline only, all
aprons white. Black outlines, no grey, stencil-like clarity.
```

### 2-D. 픽셀판 (사이트 화풍)
```
Same Sia and Moa pair as 16-bit SNES-era pixel art, each about 30 pixels
tall, standing side by side, crisp pixels, dark outline, keep Sia's black
hair and grey ribbon and Moa's frilly headband and plaid tie readable.
```

### 2-E. 짝 강조판 (선택)
```
Same Sia and Moa pair in the same front-facing standing pose, but Moa
lightly holding Sia's sleeve with one hand, both with their basic
expressions. Everything else identical.
```
> 2-E는 '세트'라는 인상이 강해지지만, 손 동작이 들어가 기본형에서 조금 벗어난다. 2-A와 나란히 놓고 비교용으로만 뽑는다.

---

## 3. 고를 때 확인할 것

- [ ] 48×48로 줄여도 누구인지 알아볼 수 있는가
- [ ] 하루: 번 2개가 귀가 아니라 머리로 보이는가, 남색 가운데 줄이 살아 있는가
- [ ] 시아모아: 시아 왼쪽·모아 오른쪽 배치와 키 차이가 맞는가, 흑발·회색 리본 / 프릴 머리띠·체크 타이가 구별되는가
- [ ] 점 눈·작은 입처럼 기존 유명 캐릭터의 얼굴 문법으로 흐르지 않았는가
- [ ] 흑백판에서도 형태가 무너지지 않는가
- [ ] 글자·배경·그림자가 들어가지 않았는가

## 4. 고른 다음

1. 같은 시안의 굵은 외곽선판·연한 선판·흑백판 중 출원본 결정 (흑백판 1건이 범위는 가장 넓음)
2. 사람이 선과 면을 정리해 벡터로 다시 그리기 (최종 출원 도안)
3. KIPRIS 도형 검색으로 선행 조사 (소녀·인물 전신, 메이드 복장 계열 비엔나 코드)
4. 출원: 조수하루 도안(41류) 1건, 시아모아 듀오 도안(41류) 1건, AHNBOAT(41류) 1건. 9류(이모티콘)·굿즈 류는 사업이 열릴 때 같은 도안으로 추가
