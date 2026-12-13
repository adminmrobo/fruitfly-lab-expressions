---
id: E07
slug: explaining
character: 작화선생 (Drawing Teacher)
category: assistant   # 업무
expression_ko: 설명
expression_en: Explaining
spec_file: specs/teacher/expressions/E07_explaining.md
image_file: images/teacher/E07_explaining.png
image_status: generated   # pending → generated → approved
core_ref: specs/teacher/00_character_core.md
reference_images: [refs/original/teacher_sheet_pixel.png, images/teacher/E13_neutral.png]
original_match: "없음 (신규 표정)"
version: 0.1
---

# 작화선생 · E07 · 설명 (Explaining)

> 이 명세서는 **`images/teacher/E07_explaining.png`** 한 장에만 대응합니다. 파일명 앞의 ID(`E07`)로 명세와 이미지가 1:1로 연결됩니다. 하루 `E07`와 같은 표정 정의를 씁니다.

## 1. 감정 의도
정보를 또렷하게 풀어 전달하는 업무 기본 표정.

## 2. 사용 상황
개념 설명, 튜토리얼

## 3. 원본 대응
없음 (신규 표정)

## 4. 부위별 지시
| 부위 | 지시 |
|---|---|
| 눈썹 | 한쪽만 살짝 올림 |
| 눈 | 또렷하게 정면 응시 |
| 입 | 말하는 중인 작은 입, 입꼬리 살짝 올림 |
| 볼·피부 | 옅은 홍조 |
| 머리·자세 | 정면 |
| 손·제스처 | 검지를 세움 또는 클립보드를 듦 |
| 만화 이펙트 | 없음 |

## 5. 고정 항목 (변경 금지)
`00_character_core.md` 2절의 **아이덴티티 고정값**(짙은 남색 단발(턱 길이), 왼쪽 귀에 꽂은 노란 연필, 회색 눈, 소매를 걷은 회색 작업 셔츠, 30대 후반 성인 얼굴)은 어떤 표정에서도 바꾸지 않습니다.

## 6. 대사 예시
- (작성 예정)

## 7. 생성 프롬프트 (EN) — 완성형, 그대로 붙여 넣기
```text
the drawing teacher, a calm mature anime woman in her late thirties who teaches drawing in a research lab, chin-length straight dark navy bob hair, a yellow pencil tucked behind her left ear, gray eyes, defined nose, gray work shirt with sleeves rolled up to the elbows, no glasses, no hair accessories other than the pencil, calm explaining expression, one eyebrow slightly raised, clear gray eyes looking at the viewer, mouth slightly open mid-speech with a gentle smile, index finger raised, bust-up portrait from chest up, facing viewer, centered, same framing as the reference expression sheet, detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words, plain flat light gray background, same character as the reference image, identical design and colors
```

## 8. 네거티브 프롬프트 (EN)
```text
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, multiple characters, glasses, long hair, hair buns, ponytail, headband, maid outfit, lab coat, school uniform, childlike face, chibi, different hair color, extra fingers, deformed hands
```

## 9. 금지 사항
- 안경 착용, 긴 머리·묶은 머리·번
- 연필 이외의 머리 장식
- 랩코트·메이드복·교복 같은 다른 식구의 의상
- 어려 보이는 얼굴·꼬마 체형 (30대 후반 성인)
- 다른 표정 ID와 구분되지 않는 결과

## 10. 검수 체크리스트
- [ ] 설정 시트·`E13_neutral`과 나란히 놓았을 때 같은 캐릭터로 보인다
- [ ] 4절의 부위별 지시가 모두 반영됐다
- [ ] 16비트 픽셀 아트 화풍이 하루·박사와 같다
- [ ] 금지 사항에 해당하는 표현이 없다
- [ ] 파일명이 `E07_explaining.png`이다
