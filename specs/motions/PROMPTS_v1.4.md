# 동작 팩 fight 1.4 — 회피 시트 2장 지침서 (예정)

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
Pixel art sprite sheet of one original character: chibi scientist (big head, about 2.5 heads tall), thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie, dark trousers, brown shoes, side view (3/4 toward the viewer). IMPORTANT: the character faces RIGHT in every frame (looking toward the right edge of the image, the opponent is on the RIGHT side). Do not mirror; keep the white hair streak on the same side as in the attached reference. Grid 4 columns x 2 rows, aspect ratio 16:9. Row 1: back-step dodge, 4 frames: ready stance with fists up; lean the upper body back away from an incoming punch from the RIGHT; quick hop backward toward the LEFT, both feet off the ground a little; land and settle in the ready stance, still facing RIGHT. Row 2: duck dodge, 4 frames: bend the knees quickly; duck low with the head down and both forearms raised near the head; stay crouched low, eyes still looking to the RIGHT; spring back up to the ready stance. Same face, same proportions, same colors in every frame; only the pose changes. Keep the white hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines, no afterimages.
```

---

### A11 · 하루 · 기본 E · 회피
- 첨부: A1_asst.png, A2_asst.png, A3_asst.png, haru E13_neutral.png, haru_sheet.png
- 구간: 뒤로 피하기 1–4 (상대는 왼쪽, 몸은 오른쪽으로 물러남) · 숙여 피하기 5–8

```
Pixel art sprite sheet of one original character: chibi girl researcher (big head, about 2.5 heads tall, slightly shorter than the doctor), long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, blue jeans, white sneakers, side view (3/4 toward the viewer). IMPORTANT: the character faces LEFT in every frame (looking toward the left edge of the image, the opponent is on the LEFT side). Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. Row 1: back-step dodge, 4 frames: ready stance with fists up; lean the upper body back away from an incoming punch from the LEFT; quick hop backward toward the RIGHT, both feet off the ground a little; land and settle in the ready stance, still facing LEFT. Row 2: duck dodge, 4 frames: bend the knees quickly; duck low with the head down and both forearms raised near the head; stay crouched low, eyes still looking to the LEFT; spring back up to the ready stance. Same face, same proportions, same colors in every frame; only the pose changes. Keep the navy hair streak on the same side in every frame. Never mirror the character. 16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines, no afterimages.
```

---

## 받은 뒤 하는 일
1. `images/_sheets/motion/D11_doc.png`·`A11_asst.png`로 저장하고, 칸을 잘라 회색 배경을 지운 프레임을 `images/motions/doctor/`·`haru/`에 넣습니다(`specials/cut_sheet.py`와 같은 방식, 발 기준선 공통).
2. `motions.json`의 planned에서 D11·A11을 sheets로 옮기고 frames·frame_size·ground_y·ref_frame을 채웁니다. 7개 언어판 갤러리를 다시 만듭니다.
3. markov_player: 조수 행동 '회피'에 A11 1–4(뒤로 피하기)를, 박사가 회피를 예측했을 때의 대응에 D11을 씁니다. used_by의 status를 live로 바꿉니다.

## 시아·모아로 넓히기 (선택)
같은 배열로 S16(시아, 오른쪽, D11 대응)·M17(모아, 왼쪽, A11 대응)을 만들 수 있습니다. 프롬프트는 위 문장에서 캐릭터 외형 부분만 `motions.json`의 characters.sia / characters.moa 묘사로 바꿉니다.
