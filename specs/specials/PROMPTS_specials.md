# 필살기 쇼케이스 · Genspark 이미지 프롬프트 (v1.0, 2026-11-30)

캐릭터 6명 × 필살기 3개 = **18개**. 필살기마다 두 화면을 씁니다.

| 화면 | 무엇 | 그림 |
|---|---|---|
| 필살기 화면 | 한 장에 핵심 자세 4~5개를 시간 순서로 늘어놓고, 궤적·충격 효과를 그린 쇼케이스 | **Genspark로 새로 만든다** (`images/specials/{캐릭터}/{ID}_showcase.webp`) |
| 동적 화면 | 동작 시트 프레임 8장을 궤적을 따라 움직이며 잔상·충격 효과를 코드로 그린다 | 기존 프레임 사용. 초파리·주판봇은 새 시트 F4~F6 · R3~R5를 만든다 |

## 쓰는 법
1. **Genspark 대화 하나 = 요청문 파일 하나**(`requests/` 폴더, 캐릭터당 1개). 같은 캐릭터 3장을 한 대화에서 차례로 만든다.
2. 대화를 시작할 때 각 프롬프트 아래의 **첨부할 참고 그림**을 함께 올린다. 방향이 맞는 시트를 넣어야 방향이 흔들리지 않는다.
3. 커맨드 입력(화살표·버튼)은 그림에 넣지 않는다. 페이지가 그림 위 빈 모서리에 코드로 얹는다. 그래서 프롬프트가 한쪽 위 모서리를 비우게 한다.
4. 받은 그림은 16:9 → **1600×900 WebP**로 줄여 `images/specials/{캐릭터}/{ID}_showcase.webp` 이름으로 넣는다. 넣기만 하면 페이지가 자동으로 바꿔 보여 준다(없으면 프레임으로 합성한 임시 화면).
5. 처음 받은 참고 그림(다른 작가의 팬아트)은 **첨부하지 않는다**. 구성(시간 순서 자세 + 궤적 + 충격 효과 + 커맨드 표기)만 글로 옮겼다. 다른 작품의 캐릭터·의상·이름이 나오면 다시 만든다.
6. 같은 대화에서 다음 장으로 넘어갈 때 구도가 앞 장을 따라가면 `Keep the same character, new move:` 로 시작해 붙인다.

## 커맨드 읽는 법
화살표는 캐릭터가 **보는 쪽 기준**입니다. 오른쪽을 보는 박사·시아·초파리는 앞 = →, 왼쪽을 보는 하루·모아·주판봇은 앞 = ←. `(모으기)`는 그 방향을 약 2초 누르고 있다가 반대로 넣는다는 뜻. 약손·강손·약발·강발은 약한/강한 손 공격·발 공격.


## 한눈에 보기

| ID | 캐릭터 | 필살기 | 커맨드 | 보는 쪽 | 필살기 화면 | 동적 화면 프레임 |
|---|---|---|---|---|---|---|
| D5 | 박사 | 특이값 분해 참 | ↓ ↘ → + 강손 | 오른쪽 | 만들기 | D5 기존 |
| D6 | 박사 | 브로드캐스트 웨이브 | ← (모으기) → + 강손 | 오른쪽 | 만들기 | D6 기존 |
| D7 | 박사 | 역전파 카운터 | ↓ ↙ ← + 약손 | 오른쪽 | 만들기 | D7 기존 |
| A5 | 하루 | 원-핫 연타 | 약손 연타 | 왼쪽 | 만들기 | A5 기존 |
| A6 | 하루 | 경사하강 킥 | ↓ ↙ ← + 강발 | 왼쪽 | 만들기 | A6 기존 |
| A10 | 하루 | 역전파 카운터 | ↓ ↘ → + 약손 | 왼쪽 | 만들기 | A10 기존 |
| S5 | 시아 | 결측치 걸레질 | ↓ ↘ → + 강발 | 오른쪽 | 만들기 | S5 기존 |
| S6 | 시아 | 정규화 쟁반 돌리기 | → ↓ ↘ + 강손 | 오른쪽 | 만들기 | S6 기존 |
| S7 | 시아 | 역전파 카운터 | ↓ ↙ ← + 약손 | 오른쪽 | 만들기 | S7 기존 |
| M5 | 모아 | 이상치 먼지털이 | 약손 연타 | 왼쪽 | 만들기 | M5 기존 |
| M6 | 모아 | 배치 서빙 | ↓ ↙ ← + 강손 | 왼쪽 | 만들기 | M6 기존 |
| M7 | 모아 | 역전파 카운터 | ↓ ↘ → + 약손 | 왼쪽 | 만들기 | M7 기존 |
| F4 | 초파리 | 드롭아웃 분신술 | ↓ ↘ → + 약발 | 오른쪽 | 만들기 | F4 새 시트 (1.3) |
| F5 | 초파리 | 겹눈 교차검증 빔 | ← ↙ ↓ ↘ → + 강손 | 오른쪽 | 만들기 | F5 새 시트 (1.3) |
| F6 | 초파리 | 가설 검정 급강하 | → ↓ ↘ + 강발 | 오른쪽 | 만들기 | F6 새 시트 (1.3) |
| R3 | 주판봇 | 주판알 미니배치 난사 | ↓ ↙ ← + 약손 | 왼쪽 | 만들기 | R3 새 시트 (1.3) |
| R4 | 주판봇 | 과적합 무한궤도 돌진 | → (모으기) ← + 강발 | 왼쪽 | 만들기 | R4 새 시트 (1.3) |
| R5 | 주판봇 | 확신 100% 안테나 낙뢰 | ↓ ↓ + 강손 | 왼쪽 | 만들기 | R5 새 시트 (1.3) |

## 01. 박사 (Doctor) · 보는 쪽 오른쪽

### D5 · 특이값 분해 참 (Singular Value Chop)
- 커맨드: **↓ ↘ → + 강손** · 동작: 보라 불꽃을 모아 한 번에 내리친다. 큰 줄기만 남기고 잘라 내는 특이값 분해처럼.
- 저장 이름: `images/specials/doctor/D5_showcase.webp`
- 첨부할 참고 그림: `images/doctor/E13_neutral.png`, `images/_sheets/motion/D5_doc.png`

```
Pixel art special-move showcase illustration of one original character: chibi scientist (big head, about 2.5 heads tall), thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie, dark trousers, brown shoes. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Singular Value Chop): gathering a purple flame in the right hand, raising the open hand high, stepping in, chopping straight down with the open hand, holding the finished pose. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a big purple and white star-shaped impact burst in front of the final chop, with small pixel sparks flying out. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the white hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### D6 · 브로드캐스트 웨이브 (Broadcast Wave)
- 커맨드: **← (모으기) → + 강손** · 동작: 작은 손바닥 기운이 넓게 퍼지는 파동이 된다. 작은 배열이 큰 배열로 퍼지는 브로드캐스팅처럼.
- 저장 이름: `images/specials/doctor/D6_showcase.webp`
- 첨부할 참고 그림: `images/doctor/E13_neutral.png`, `images/_sheets/motion/D6_doc.png`

```
Pixel art special-move showcase illustration of one original character: chibi scientist (big head, about 2.5 heads tall), thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie, dark trousers, brown shoes. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Broadcast Wave): crouching to gather energy, pushing both palms forward, releasing the blast, holding both palms out. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: three widening sky-blue arc waves flying forward from the palms, the farthest one breaking into a light blue burst. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the white hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### D7 · 역전파 카운터 (Backprop Counter)
- 커맨드: **↓ ↙ ← + 약손** · 동작: 맞은 만큼 거꾸로 되돌려 준다. 오차를 뒤로 보내 고치는 역전파처럼.
- 저장 이름: `images/specials/doctor/D7_showcase.webp`
- 첨부할 참고 그림: `images/doctor/E13_neutral.png`, `images/_sheets/motion/D7_doc.png`

```
Pixel art special-move showcase illustration of one original character: chibi scientist (big head, about 2.5 heads tall), thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie, dark trousers, brown shoes. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Backprop Counter): guarding with crossed arms, sliding one step back, a golden glow flashing on the arms, lunging forward with a straight counter punch. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a golden ring-shaped shockwave and a gold star burst at the fist. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the white hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

## 02. 하루 (Haru) · 보는 쪽 왼쪽

### A5 · 원-핫 연타 (One-Hot Barrage)
- 커맨드: **약손 연타** · 동작: 한 번에 주먹 하나만 앞으로. 한 자리만 1인 원-핫 인코딩처럼.
- 저장 이름: `images/specials/haru/A5_showcase.webp`
- 첨부할 참고 그림: `images/haru/E13_neutral.png`, `images/_sheets/motion/A5_asst.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl researcher (big head, about 2.5 heads tall, slightly shorter than the doctor), long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, blue jeans, white sneakers. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (One-Hot Barrage): stepping in, rapid alternating straight punches with one fist forward at a time, the final punch fully extended. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: many small pink star-shaped hit sparks in a row in front of the fists, the last one bigger. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the navy hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### A6 · 경사하강 킥 (Gradient Descent Kick)
- 커맨드: **↓ ↙ ← + 강발** · 동작: 높이 뛰어 비탈을 따라 내려오며 찬다. 기울기를 따라 내려가는 경사하강법처럼.
- 저장 이름: `images/specials/haru/A6_showcase.webp`
- 첨부할 참고 그림: `images/haru/E13_neutral.png`, `images/_sheets/motion/A6_asst.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl researcher (big head, about 2.5 heads tall, slightly shorter than the doctor), long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, blue jeans, white sneakers. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 5 times as a time-lapse of one special move (Gradient Descent Kick): running up, jumping high, tucking in the air, a diagonal flying kick going downward, landing on one knee. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a large orange and yellow spiky impact burst at the kicking foot, with a curved orange motion trail along the jump path. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the navy hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### A10 · 역전파 카운터 (Backprop Counter)
- 커맨드: **↓ ↘ → + 약손** · 동작: 막고, 물러섰다가, 받은 힘을 그대로 돌려준다.
- 저장 이름: `images/specials/haru/A10_showcase.webp`
- 첨부할 참고 그림: `images/haru/E13_neutral.png`, `images/_sheets/motion/A10_asst.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl researcher (big head, about 2.5 heads tall, slightly shorter than the doctor), long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, blue jeans, white sneakers. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Backprop Counter): guarding, sliding one step back, a golden glow on the arms, lunging forward with a counter palm strike. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a golden ring-shaped shockwave and a gold star burst at the hand. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the navy hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

## 03. 시아 (Sia) · 보는 쪽 오른쪽

### S5 · 결측치 걸레질 (Missing-Value Mop)
- 커맨드: **↓ ↘ → + 강발** · 동작: 낮게 미끄러지며 빈 곳을 닦아 낸다. 비어 있는 값을 정리하는 결측치 처리처럼.
- 저장 이름: `images/specials/sia/S5_showcase.webp`
- 첨부할 참고 그림: `images/sia/E13_neutral.png`, `images/_sheets/motion/S5_sia.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl maid intern (big head, about 2.5 heads tall, slightly shorter than the assistant), long straight jet-black hair to the waist with side-swept bangs, gray eyes, small silver earrings, no headdress, charcoal-black long-sleeved maid dress with white lace cuffs, large gray bow at the collar, long white frilled apron tied with a big bow at the back, white socks, black flat shoes. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Missing-Value Mop): pulling a white cleaning cloth from the apron, crouching low, sliding forward with a long sweeping wipe, spinning once, the cloth fully extended. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a long teal sweeping arc along the floor and a teal and white burst at the end of the cloth, small clean sparkles. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the side-swept bangs parted on the same side in every frame. No headdress. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### S6 · 정규화 쟁반 돌리기 (Normalization Tray Spin)
- 커맨드: **→ ↓ ↘ + 강손** · 동작: 쟁반을 고르게 돌려 날린다. 값의 크기를 고르게 맞추는 정규화처럼.
- 저장 이름: `images/specials/sia/S6_showcase.webp`
- 첨부할 참고 그림: `images/sia/E13_neutral.png`, `images/_sheets/motion/S6_sia.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl maid intern (big head, about 2.5 heads tall, slightly shorter than the assistant), long straight jet-black hair to the waist with side-swept bangs, gray eyes, small silver earrings, no headdress, charcoal-black long-sleeved maid dress with white lace cuffs, large gray bow at the collar, long white frilled apron tied with a big bow at the back, white socks, black flat shoes. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Normalization Tray Spin): holding a round silver tray, spinning it on one finger, winding up, throwing the spinning tray forward, catching it again. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: the spinning silver tray flying forward with circular silver motion rings, a silver-white burst where it strikes. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the side-swept bangs parted on the same side in every frame. No headdress. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### S7 · 역전파 카운터 (Backprop Counter)
- 커맨드: **↓ ↙ ← + 약손** · 동작: 차분하게 받아 넘기고 한 번에 되돌린다.
- 저장 이름: `images/specials/sia/S7_showcase.webp`
- 첨부할 참고 그림: `images/sia/E13_neutral.png`, `images/_sheets/motion/S7_sia.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl maid intern (big head, about 2.5 heads tall, slightly shorter than the assistant), long straight jet-black hair to the waist with side-swept bangs, gray eyes, small silver earrings, no headdress, charcoal-black long-sleeved maid dress with white lace cuffs, large gray bow at the collar, long white frilled apron tied with a big bow at the back, white socks, black flat shoes. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Backprop Counter): a calm guard, a small step back, a golden glow on the hands, a quick forward counter strike. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a golden ring-shaped shockwave and a gold star burst at the hand. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the side-swept bangs parted on the same side in every frame. No headdress. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

## 04. 모아 (Moa) · 보는 쪽 왼쪽

### M5 · 이상치 먼지털이 (Outlier Duster)
- 커맨드: **약손 연타** · 동작: 튀어나온 먼지만 골라 털어 낸다. 혼자 동떨어진 이상치를 찾아내는 것처럼.
- 저장 이름: `images/specials/moa/M5_showcase.webp`
- 첨부할 참고 그림: `images/moa/E13_neutral.png`, `images/_sheets/motion/M5_moa.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl maid intern (big head, about 2.5 heads tall, the smallest of the human characters), long ash-beige hair to the waist with wavy ends, white frilled maid headband, amber-brown eyes, camel knit cardigan over a white shirt with a red and navy plaid bow tie, white frilled apron, black skirt, white socks, brown loafers. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Outlier Duster): pulling out a fluffy feather duster, twirling it, rapid dusting swipes high and low, one big final flick. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a cloud of small yellow sparkles and dust puffs in front of the duster, one bigger yellow star burst at the final flick. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the white headband and the ribbon over the left ear on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### M6 · 배치 서빙 (Batch Serving)
- 커맨드: **↓ ↙ ← + 강손** · 동작: 찻잔을 한 번에 여러 개씩 내보낸다. 데이터를 묶음으로 보내는 배치처럼.
- 저장 이름: `images/specials/moa/M6_showcase.webp`
- 첨부할 참고 그림: `images/moa/E13_neutral.png`, `images/_sheets/motion/M6_moa.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl maid intern (big head, about 2.5 heads tall, the smallest of the human characters), long ash-beige hair to the waist with wavy ends, white frilled maid headband, amber-brown eyes, camel knit cardigan over a white shirt with a red and navy plaid bow tie, white frilled apron, black skirt, white socks, brown loafers. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Batch Serving): holding a tray with three teacups, stepping forward, sliding the cups forward one batch at a time, a polite bow. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: three small pink teacups flying forward in a neat row with soft pink trails, a pink and cream burst where they land. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the white headband and the ribbon over the left ear on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### M7 · 역전파 카운터 (Backprop Counter)
- 커맨드: **↓ ↘ → + 약손** · 동작: 깜짝 놀라 물러섰다가 용기를 내 되돌려 준다.
- 저장 이름: `images/specials/moa/M7_showcase.webp`
- 첨부할 참고 그림: `images/moa/E13_neutral.png`, `images/_sheets/motion/M7_moa.png`

```
Pixel art special-move showcase illustration of one original character: chibi girl maid intern (big head, about 2.5 heads tall, the smallest of the human characters), long ash-beige hair to the waist with wavy ends, white frilled maid headband, amber-brown eyes, camel knit cardigan over a white shirt with a red and navy plaid bow tie, white frilled apron, black skirt, white socks, brown loafers. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Backprop Counter): a surprised guard, a hop back, a golden glow on the hands, a brave forward counter push. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a golden ring-shaped shockwave and a gold star burst at the hands. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Keep the white headband and the ribbon over the left ear on the same side in every frame. Never mirror the character. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

## 05. 초파리 (Fruit Fly) · 보는 쪽 오른쪽

### F4 · 드롭아웃 분신술 (Dropout Clones)
- 커맨드: **↓ ↘ → + 약발** · 동작: 분신 몇 개가 아무렇게나 꺼지며 돌진한다. 뉴런 몇 개를 꺼 두고 학습하는 드롭아웃처럼.
- 저장 이름: `images/specials/fruitfly/F4_showcase.webp`
- 첨부할 참고 그림: `images/fruitfly/E13_neutral.png`, `images/_sheets/motion/F4_fly.png` (초파리·주판봇 시트는 생김새 참고용 — 방향은 따르지 말 것)

```
Pixel art special-move showcase illustration of one original character: anthropomorphic fruit fly researcher, small (about 40% of the doctor's height), black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables at the back, white lab coat over a black vest, black gloves, transparent wings. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Dropout Clones): buzzing the wings, dashing forward low, leaving faint see-through copies of itself behind, some copies fading out, a quick kick. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a red and white star burst at the kicking foot, half-transparent afterimage copies of the fruit fly along the dash. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Six limbs total (two arms, four legs) stay visible and consistent. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### F5 · 겹눈 교차검증 빔 (Compound-Eye Cross-Validation Beam)
- 커맨드: **← ↙ ↓ ↘ → + 강손** · 동작: 겹눈에서 가는 빛 다섯 줄을 차례로 쏜다. 데이터를 다섯 번 나눠 확인하는 교차검증처럼.
- 저장 이름: `images/specials/fruitfly/F5_showcase.webp`
- 첨부할 참고 그림: `images/fruitfly/E13_neutral.png`, `images/_sheets/motion/F5_fly.png` (초파리·주판봇 시트는 생김새 참고용 — 방향은 따르지 말 것)

```
Pixel art special-move showcase illustration of one original character: anthropomorphic fruit fly researcher, small (about 40% of the doctor's height), black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables at the back, white lab coat over a black vest, black gloves, transparent wings. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Compound-Eye Cross-Validation Beam): adjusting the helmet, the big red compound eyes glowing, leaning forward, five thin red beams shooting forward from the eyes, recovering. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: five thin parallel red light beams flying forward, a red and white burst where the beams meet. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Six limbs total (two arms, four legs) stay visible and consistent. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### F6 · 가설 검정 급강하 (Hypothesis-Test Dive)
- 커맨드: **→ ↓ ↘ + 강발** · 동작: 높이 떠올라 살핀 뒤 한 지점으로 내리꽂는다. 의심을 확인하고 결론을 내리는 가설 검정처럼.
- 저장 이름: `images/specials/fruitfly/F6_showcase.webp`
- 첨부할 참고 그림: `images/fruitfly/E13_neutral.png`, `images/_sheets/motion/F6_fly.png` (초파리·주판봇 시트는 생김새 참고용 — 방향은 따르지 말 것)

```
Pixel art special-move showcase illustration of one original character: anthropomorphic fruit fly researcher, small (about 40% of the doctor's height), black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables at the back, white lab coat over a black vest, black gloves, transparent wings. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 5 times as a time-lapse of one special move (Hypothesis-Test Dive): crouching, flying straight up with fast wings, pausing high to look down, diving diagonally forward feet first, landing in a ready stance. The poses are spread from the lower left toward the right, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces RIGHT in every pose (the attacking hand, leg or prop reaches to the RIGHT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a blue spiky impact burst at the landing point and a blue motion trail along the dive. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-left quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. Six limbs total (two arms, four legs) stay visible and consistent. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

#### 초파리 새 동작 시트 (동적 화면용, 4×2 = 8프레임)

##### F4 시트 · 드롭아웃 분신술
- 저장 이름: `images/_sheets/motion/F4_fly.png`

```
Pixel art sprite sheet of one original character: anthropomorphic fruit fly researcher, small (about 40% of the doctor's height), black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables at the back, white lab coat over a black vest, black gloves, transparent wings, side view (3/4 toward the viewer). IMPORTANT: the character faces RIGHT in every frame (looking toward the right edge of the image, the attack reaches to the RIGHT). Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. special: dropout clones, 8 frames, read left to right then top to bottom: buzz the wings, lean forward, dash forward toward the RIGHT low to the ground, keep dashing, a quick flying kick toward the RIGHT with one leg, land, wings flutter, stand. Same face, same proportions, same colors in every frame; only the pose changes. Six limbs total (two arms, four legs) stay visible and consistent. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines.
```

##### F5 시트 · 겹눈 교차검증 빔
- 저장 이름: `images/_sheets/motion/F5_fly.png`

```
Pixel art sprite sheet of one original character: anthropomorphic fruit fly researcher, small (about 40% of the doctor's height), black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables at the back, white lab coat over a black vest, black gloves, transparent wings, side view (3/4 toward the viewer). IMPORTANT: the character faces RIGHT in every frame (looking toward the right edge of the image, the attack reaches to the RIGHT). Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. special: compound-eye cross-validation beam, 8 frames, read left to right then top to bottom: adjust the helmet with one hand, the big red compound eyes start glowing, lean forward toward the RIGHT, eyes glow brightest, hold the pose, glow fades, step back, stand. Same face, same proportions, same colors in every frame; only the pose changes. Six limbs total (two arms, four legs) stay visible and consistent. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines.
```

##### F6 시트 · 가설 검정 급강하
- 저장 이름: `images/_sheets/motion/F6_fly.png`

```
Pixel art sprite sheet of one original character: anthropomorphic fruit fly researcher, small (about 40% of the doctor's height), black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables at the back, white lab coat over a black vest, black gloves, transparent wings, side view (3/4 toward the viewer). IMPORTANT: the character faces RIGHT in every frame (looking toward the right edge of the image, the attack reaches to the RIGHT). Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. special: hypothesis-test dive, 8 frames, read left to right then top to bottom: crouch, fly straight up with fast wings, hover high looking down, start a diagonal dive toward the RIGHT feet first, dive kick toward the RIGHT, land, wings fold, stand. Same face, same proportions, same colors in every frame; only the pose changes. Six limbs total (two arms, four legs) stay visible and consistent. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines.
```

## 06. 주판봇 (AbaBot) · 보는 쪽 왼쪽

### R3 · 주판알 미니배치 난사 (Abacus Mini-Batch Volley)
- 커맨드: **↓ ↙ ← + 약손** · 동작: 주판알을 몇 개씩 묶어 연달아 튕긴다. 데이터를 작은 묶음으로 나눠 보내는 미니배치처럼.
- 저장 이름: `images/specials/jupanbot/R3_showcase.webp`
- 첨부할 참고 그림: `images/jupanbot/E13_neutral.png`, `images/_sheets/motion/R3_robo.png` (초파리·주판봇 시트는 생김새 참고용 — 방향은 따르지 말 것)

```
Pixel art special-move showcase illustration of one original character: boxy beige retro CRT-monitor robot (about 70% of the doctor's height), dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Abacus Mini-Batch Volley): raising the wooden abacus, aiming it forward, flicking beads forward in small groups, the screen face grinning. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: groups of small round red-brown beads flying forward in short bursts, small brown pixel sparks where they hit. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. No round white head, no yellow eyes, no ball antenna, no chest lights, no floating, no gold coins. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### R4 · 과적합 무한궤도 돌진 (Overfit Tread Rush)
- 커맨드: **→ (모으기) ← + 강발** · 동작: 한 길로만 너무 세게 달리다 멈추지 못한다. 연습 문제에만 너무 맞춘 과적합처럼.
- 저장 이름: `images/specials/jupanbot/R4_showcase.webp`
- 첨부할 참고 그림: `images/jupanbot/E13_neutral.png`, `images/_sheets/motion/R4_robo.png` (초파리·주판봇 시트는 생김새 참고용 — 방향은 따르지 말 것)

```
Pixel art special-move showcase illustration of one original character: boxy beige retro CRT-monitor robot (about 70% of the doctor's height), dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 5 times as a time-lapse of one special move (Overfit Tread Rush): revving the tank treads in place, leaning forward, charging forward at full speed, ramming, skidding to a stop and wobbling. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a mint green ram burst at the front, dust clouds and tread marks behind. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. No round white head, no yellow eyes, no ball antenna, no chest lights, no floating, no gold coins. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

### R5 · 확신 100% 안테나 낙뢰 (Antenna Bolt of 100% Certainty)
- 커맨드: **↓ ↓ + 강손** · 동작: 확신에 찬 안테나가 번개를 부른다. 너무 확신하면 엉뚱한 곳에 떨어지기도 한다.
- 저장 이름: `images/specials/jupanbot/R5_showcase.webp`
- 첨부할 참고 그림: `images/jupanbot/E13_neutral.png`, `images/_sheets/motion/R5_robo.png` (초파리·주판봇 시트는 생김새 참고용 — 방향은 따르지 말 것)

```
Pixel art special-move showcase illustration of one original character: boxy beige retro CRT-monitor robot (about 70% of the doctor's height), dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus. One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. The same character appears 4 times as a time-lapse of one special move (Antenna Bolt of 100% Certainty): raising both arms, the antenna bead glowing, a lightning bolt coming down, the screen face proud, then dizzy. The poses are spread from the lower right toward the left, slightly overlapping like a motion sequence, each later pose a little more dynamic. IMPORTANT: the character faces LEFT in every pose (the attacking hand, leg or prop reaches to the LEFT). Do not mirror. Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: a bright yellow zigzag lightning bolt striking the ground in front, a yellow and white burst on the ground. Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. Leave the top-right quarter of the image completely empty (a command input will be added there later by code). Same face, same proportions, same colors in every pose; only the pose changes. No round white head, no yellow eyes, no ball antenna, no chest lights, no floating, no gold coins. 16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, no signature, no watermark, no logo, no other characters, no audience, no scenery.
```

#### 주판봇 새 동작 시트 (동적 화면용, 4×2 = 8프레임)

##### R3 시트 · 주판알 미니배치 난사
- 저장 이름: `images/_sheets/motion/R3_robo.png`

```
Pixel art sprite sheet of one original character: boxy beige retro CRT-monitor robot (about 70% of the doctor's height), dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus, side view (3/4 toward the viewer). IMPORTANT: the character faces LEFT in every frame (looking toward the left edge of the image, the attack reaches to the LEFT). Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. special: abacus mini-batch volley, 8 frames, read left to right then top to bottom: raise the wooden abacus, aim it toward the LEFT, flick beads toward the LEFT with one hand, flick again, flick again, the screen face grinning, lower the abacus, idle. Same face, same proportions, same colors in every frame; only the pose changes. No round white head, no yellow eyes, no ball antenna, no chest lights, no floating, no gold coins. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines.
```

##### R4 시트 · 과적합 무한궤도 돌진
- 저장 이름: `images/_sheets/motion/R4_robo.png`

```
Pixel art sprite sheet of one original character: boxy beige retro CRT-monitor robot (about 70% of the doctor's height), dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus, side view (3/4 toward the viewer). IMPORTANT: the character faces LEFT in every frame (looking toward the left edge of the image, the attack reaches to the LEFT). Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. special: overfit tread rush, 8 frames, read left to right then top to bottom: rev the tank treads in place, lean forward toward the LEFT, charge toward the LEFT, keep charging, ram forward toward the LEFT, skid, wobble, recover. Same face, same proportions, same colors in every frame; only the pose changes. No round white head, no yellow eyes, no ball antenna, no chest lights, no floating, no gold coins. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines.
```

##### R5 시트 · 확신 100% 안테나 낙뢰
- 저장 이름: `images/_sheets/motion/R5_robo.png`

```
Pixel art sprite sheet of one original character: boxy beige retro CRT-monitor robot (about 70% of the doctor's height), dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus, side view (3/4 toward the viewer). IMPORTANT: the character faces LEFT in every frame (looking toward the left edge of the image, the attack reaches to the LEFT). Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. special: antenna bolt of 100% certainty, 8 frames, read left to right then top to bottom: raise both arms, the antenna bead glows, lean back proudly, arms high, lightning pose with the antenna, screen face proud, screen face dizzy, recover. Same face, same proportions, same colors in every frame; only the pose changes. No round white head, no yellow eyes, no ball antenna, no chest lights, no floating, no gold coins. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines.
```
