# 섬세한 감정 표현 — 명세 (subtle v1.0, 2026-12-16)

`subtle.json` 하나를 7개 언어 페이지(`subtle.html`, `subtle.en.html` …)가 함께 읽습니다.

## 모은 범위
- 구조 먼저 그리기 연구실(adminmrobo-structure_first_drawing_lab, structure_first_drawing_lab_01·02), drawing_lab_01~17, drawing_lab_fun·fun_02, character_x_ai·_classify·_generate
- 그림 목록은 ahnboat_lab_gallery의 `data/gallery.json`에서, drawing_lab_13은 저장소에서 직접 가져왔습니다(갤러리 색인에 없음).
- 뺀 것: 갤러리 가져오기(`GX-E###`)에 이미 있는 그림, 표정 라이브러리 E01~E24 사본, 옷 주름·포즈·장면·화풍·얼굴 구조 그림, 전신 위주 그림

## 항목
| 필드 | 뜻 |
|---|---|
| id | `S001`부터. 계열 → 세기 → 배우 순서 |
| family | joy · surprise · anger · sad · dislike · fear · subtle(섬세·복합) · set(여러 감정 비교) |
| level | 1 약하게 · 2 보통 · 3 세게 |
| actors | haru · sia · moa · doctor · teacher |
| multi | 한 그림에 얼굴이 여럿이면 true |
| caption | ko는 원래 편의 그림 설명, en은 영어판 설명(없으면 짧은 기본 문장) |
| source | repo · path · page · site · content_title |
| prompt | 갤러리 색인에 남은 그림 지시문(있을 때만) |

## 나눈 방법
계열은 원래 편의 그림 설명에서 마지막 표정 낱말로, 세기는 "살짝·조금"(1)과 "크게·질끈·오열"(3) 같은 낱말로 정했습니다. 설명을 기준으로 한 것이라 그림과 다르게 읽히는 항목이 있을 수 있습니다. 세 계열 이상을 함께 다룬 비교 그림은 `set`으로 모았습니다.

## 계열별 수
- 기쁨 (joy): 107
- 놀람 (surprise): 46
- 분노 (anger): 34
- 슬픔 (sad): 45
- 싫음 (dislike): 13
- 두려움 (fear): 15
- 섬세·복합 (subtle): 108
- 여러 감정 비교 (set): 23
- 합계: 391
