# 「초파리 연구실」 캐릭터 표정 명세 — 전체 인덱스

모든 캐릭터는 **같은 포맷, 같은 표정 ID 체계(E01~E24)**를 씁니다. 그래서 "전원 E04(놀람)"처럼 캐릭터를 바꿔 가며 바로 불러올 수 있습니다. 명세는 이전 프로젝트의 원본 캐릭터 시트와 `specs/jupanbot/00_character_core.md`를 기준으로 작성했습니다.

## 캐릭터 목록
| 키 | 캐릭터 | 별칭 | 원본 표정 수 → 신규 | 원본 참조 이미지 | 기본 구도 |
|---|---|---|---|---|---|
| [`haru`](haru/README.md) | 하루 (조수) | 세나 (예명) | 6 → 24 (4배) | `haru_sheet.png`, `haru_expressions_6.png` | 가슴 위 바스트업 |
| [`doctor`](doctor/README.md) | 박사 | — | 2 → 24 (12배) | `doctor_sheet.png` | 허리 위 치비 상반신 |
| [`jupanbot`](jupanbot/README.md) | 주판봇 | AbaBot | 새로 24 (2026-11 Money-Robo 대체) | `jupanbot_ref_genspark_v0.png` | 전신 (무한궤도) |
| [`fruitfly`](fruitfly/README.md) | 초파리 | 초파리 연구원 | 6 → 24 (4배) | `fruitfly_sprites_6.png` | 전신 스프라이트 |
| [`sia`](sia/README.md) | 시아 (No.005) | 메이드 인턴 | 새로 24 (생성 예정) | `sia_sheet.png` (생성 예정) | 가슴 위 바스트업 |
| [`moa`](moa/README.md) | 모아 (No.006) | 메이드 인턴 | 새로 24 (생성 예정) | `moa_sheet.png` (생성 예정) | 가슴 위 바스트업 |
| [`teacher`](teacher/README.md) | 작화선생 | Drawing Teacher · 교사 겸 모델 | 새로 24 (2026-12-13 생성) | `teacher_sheet_pixel.png` | 가슴 위 바스트업 |
| [`x1`](x1/README.md)·[`x2`](x2/README.md)·[`x3`](x3/README.md) | 미공개 (No.007~009) | 실루엣 슬롯 | 새로 24씩 (생성 예정) | `spares_sheet.png` (생성 예정) | 가슴 위 바스트업 |

원본 이미지 위치: `refs/original/`. 로컬(Qwen) 전용 참고 그림은 [`refs/qwen_local/`](../refs/qwen_local/README.md). 모든 그림은 [공통 수위 기준](CONTENT_RATING.md)을 따릅니다. 공통 화풍은 **16비트 SNES 시대 픽셀 아트**입니다.

## 1:1 연결 규칙
```
specs/{캐릭터키}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터키}/{ID}_{slug}.png
```

## 각 표정 명세의 구성
1. 감정 의도 · 2. 사용 상황 · **3. 원본 대응** (원본 시트에 이미 있는 표정인지)
4. 부위별 지시 · 5. 고정 항목 · 6. 대사 예시
**7. 완성형 생성 프롬프트 (EN)** — 캐릭터 정의·화풍·구도·배경이 모두 들어가 있어 그대로 붙여 넣으면 됩니다
8. 네거티브 프롬프트 · 9. 금지 사항 · 10. 검수 체크리스트

## 공통 표정 ID 표
| ID | slug | 표정 | 카테고리 |
|---|---|---|---|
| E01 | joy | 기쁨 | 기본 감정 |
| E02 | sadness | 슬픔 | 기본 감정 |
| E03 | anger | 분노 | 기본 감정 |
| E04 | surprise | 놀람 | 기본 감정 |
| E05 | fear | 두려움 | 기본 감정 |
| E06 | disgust | 혐오 | 기본 감정 |
| E07 | explaining | 설명 | 업무 |
| E08 | guiding | 안내 | 업무 |
| E09 | thinking | 생각 | 업무 |
| E10 | confirming | 확인 | 업무 |
| E11 | apologizing | 사과 | 업무 |
| E12 | cheering | 응원 | 업무 |
| E13 | neutral | 기본(중립) — **기준 이미지** | 미묘한 감정 |
| E14 | sheepish | 머쓱함 | 미묘한 감정 |
| E15 | flustered | 당황 | 미묘한 감정 |
| E16 | proud | 뿌듯함 | 미묘한 감정 |
| E17 | sleepy | 졸림 | 미묘한 감정 |
| E18 | sulking | 삐짐 | 미묘한 감정 |
| E19 | sparkle_eyes | 반짝눈 | 코믹 과장 |
| E20 | sweat_drop | 식은땀 | 코믹 과장 |
| E21 | waterfall_tears | 폭포 눈물 | 코믹 과장 |
| E22 | puffed_angry | 뿔남 | 코믹 과장 |
| E23 | blank_dot_eyes | 멍(점 눈) | 코믹 과장 |
| E24 | shock | 충격 | 코믹 과장 |

## 확장 표정 (E25~, 일부 캐릭터 전용)
| ID | slug | 표정 | 대상 | 정의 |
|---|---|---|---|---|
| E25 | teehee | 데헷 (윙크·혀끝·고개 기울임) | 하루·시아·모아 | [`extensions/E25_teehee.md`](extensions/E25_teehee.md) |
| E26 | hmph | 흥 (볼 빵빵 뾰로통) | 하루·시아·모아 | [`extensions/E26_hmph.md`](extensions/E26_hmph.md) |

E01~E24 공통 세트는 그대로 두고, 일부 캐릭터만 갖는 표정을 E25부터 이어 붙입니다.

## 캐릭터별 표정 표현 방식
| 캐릭터 | 핵심 표현 파츠 |
|---|---|
| 하루 | 파란 눈 · 눈썹 · 입 · 홍조. 번·남색 줄·후드·랩코트는 고정 |
| 박사 | **굵은 검은 눈썹** · 안경 너머 눈(^ ^ 기본) · 렌즈 반사 · 보라 불꽃 |
| 주판봇 | **초록 화면 안의 민트 픽셀 눈·입**만 · 분홍 볼 픽셀 · 빨간 경보 화면 · 주판알 |
| 초파리 | **빨간 겹눈 위의 눈꺼풀·하이라이트** · 입 · 케이블·날개 움직임 · 소품(돋보기·클립보드·커피) |
| 시아 | 회색 눈 · 눈썹 · 입. 흑발·머리 장식 없음·메이드 원피스는 고정 |
| 모아 | 호박색 눈 · 눈썹 · 입 · 홍조. 흰 머리띠·카디건·체크 리본은 고정 |
| 미공개 X1~X3 | **흰 점 눈·흰 입선·볼**만. 실루엣 외곽과 포인트 색 소품은 고정 |

## 사용 순서
1. 원하는 캐릭터·표정 명세의 **7절 프롬프트**를 복사합니다.
2. 해당 캐릭터의 원본 참조 이미지를 레퍼런스로 함께 넣습니다 (원본 대응 표정은 그 칸을 1순위로).
3. 캐릭터마다 **E13**을 먼저 생성해 승인받은 뒤, 이후 표정의 2차 레퍼런스로 씁니다.
4. 결과물은 명세의 `image_file` 경로에 저장하고 `image_status`를 업데이트합니다.
5. 자동화할 때는 각 폴더의 `expressions.json`을 씁니다 (`prompt_en`, `negative_en` 포함).
