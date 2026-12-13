# Qwen 로컬 전용 참고 그림

로컬 모델(Qwen-Image-Edit-2511)로 연구실 그림을 만들 때 **이 폴더의 그림만** 참고 그림으로 씁니다. GPT·Genspark용 설정 시트(`refs/original/`, `images/sheets/`)와 픽셀 표정 라이브러리는 그대로 둡니다.

## 왜 따로 두나
- 로컬 모델은 여러 방향 모습·색 견본·테두리가 있는 **설정 시트를 그대로 베낍니다.**
- 참고 그림의 **화풍을 따라 그립니다.** 픽셀 시트를 넣으면 계단 테두리, 꼬마 시트를 넣으면 꼬마 체형이 나옵니다.
- 참고 그림은 **3장까지**만 쓰므로, 한 장에 한 인물만 깨끗하게 담겨 있어야 합니다.

## 구성 (인물마다 3장)
| 키 | 내용 | 크기(생성 → 2배) |
|---|---|---|
| `ql_<인물>_full` | 전신 정면, 평소 옷차림 | 832×1216 → 1664×2432 |
| `ql_<인물>_bust` | 가슴 위, 무표정(E13) — 고른 전신 그림(`out:ql_<인물>_full`)을 확대해 다시 그림 | 1024×1024 → 2048×2048 |
| `ql_<인물>_face` | 얼굴 확대 — 같은 방식 | 1024×1024 → 2048×2048 |

인물: 하루(`haru`) · 모아(`moa`) · 시아(`sia`) · 박사(`doctor`, 40세 안팎 성인 남성, 꼬마 아님) · 작화선생(`teacher`, 30대 후반) · 미공개 X1·X2·X3(`x1`·`x2`·`x3`, 실루엣 — 전신·바스트 2장씩. 얼굴은 흰 점 눈뿐이라 얼굴 확대는 만들지 않음)

X1~X3의 원본(`images/_sheets/spares_sheet.png`)은 픽셀 꼬마 실루엣입니다. 로컬 전용 참고 그림은 공통 수위 기준에 맞춰 **성인 비율 실루엣**으로 그리고, 색은 각자 하나(X1 분홍 리본·X2 청록 안경 반사·X3 노랑 방울)만 둡니다.

공통 조건: 한 장에 한 인물, 흰 배경, 글자·색 견본·테두리 없음, 애니풍(픽셀 아님), 성인 비율. 수위는 [공통 수위 기준](../../specs/CONTENT_RATING.md)(방송 수준까지, 성인)을 따릅니다.

## 만들기 (회원님 서버, Anaconda Prompt)
`_src/`는 생성용 원본 조각입니다. 하루·모아·시아는 애니풍 설정 시트(SH2)의 정면 전신과 큰 얼굴, 박사는 SH1 정면 전신과 카드(SH4) 얼굴, 작화선생은 drawing_lab_12의 설정 시트에서 잘랐습니다.

```bat
cd /d I:\AI\qwen\qwen_local_refs
python qwen_local_hq.py --dry-run
python qwen_local_hq.py --limit 2 --variants 3
python qwen_local_hq.py --variants 3
```
- `qwen_local_hq.py`는 `qwen_local.py`에 화질 단계(`--quality fast·high·max`, 기본 high = 8단계)와 2배 키우기(`--upscale 2`, 4x-AnimeSharp)를 더한 판입니다.
- 추가로 받을 파일: `ComfyUI\models\loras\Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors` ([lightx2v](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning)), `ComfyUI\models\upscale_models\4x-AnimeSharp.safetensors` ([Kim2091/AnimeSharp](https://huggingface.co/Kim2091/AnimeSharp)). 받은 뒤 ComfyUI를 다시 켭니다.

## 바스트·얼굴은 전신에서
참고 조각(전신·얼굴)을 붙여 바스트·얼굴을 처음부터 만들면, 참고 그림 순서를 바꿔도 전신이 나왔습니다(2026-12-13 두 번 확인). 그래서 바스트·얼굴은 먼저 만든 전신 그림 한 장만 붙이고 "구도만 바꿔 확대"하도록 고쳤습니다. 전신 후보 가운데 다른 것을 골랐다면 그 파일을 `out\ql_<인물>_full.png` 이름으로 바꿔 둔 뒤 바스트·얼굴을 만듭니다.

## 상태
- 2026-12-13: 작업 꾸러미 준비 — 처음 15장, X1~X3 6장을 더해 21장(후보 3장씩). 그림은 아직 없음 — 고른 그림은 `<인물>/` 폴더에 PNG로 넣습니다.
