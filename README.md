**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 초파리 연구실 · 캐릭터 표정 라이브러리

「초파리 연구실」 세계관 캐릭터 4명의 **표정 이미지 96장**과, 이미지 하나하나에 1:1로 연결된 **표정 명세서(MD)**를 모은 저장소입니다.

- 캐릭터 4명 × 공통 표정 24종 (E01~E24)
- 화풍: 16비트 SNES 시대 픽셀 아트
- `index.html`을 열면 갤러리에서 이미지, 명세, 생성 프롬프트를 바로 볼 수 있습니다

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions/index.vi.html) |
<!-- /i18n:langtable -->

## 캐릭터

| 키 | 캐릭터 | 별칭 · 역할 | 원본 표정 → 현재 |
|---|---|---|---|
| `haru` | **하루** | 예명 **세나** · 조수 (실험 진행·기록) | 6 → 24 |
| `doctor` | **박사** | Professor · 해설·심판·사회자 | 2 → 24 |
| `jupanbot` | **주판봇** | 주판봇 · 라이벌 B "확신" | 9 → 24 |
| `fruitfly` | **초파리** | 초파리 연구원 · 라이벌 A "의심" | 6 → 24 |
| `sia` | **시아** (No.005) | 메이드 인턴 · 심판·방청객 | 명세 24 · 이미지 24 |
| `moa` | **모아** (No.006) | 메이드 인턴 · 방청객·심판 · 정장 의상 | 명세 24 · 이미지 24 |
| `x1`·`x2`·`x3` | **미공개** (No.007~009) | 실루엣 슬롯 · 버튼을 눌러야 보임 | 명세 24씩 · 이미지 9씩 (E13·E01·E03·E02·E04·E09·E16·E15·E24) |

### 새 식구 (2026-11-11)
- 시아·모아는 하루와 **같은 표정 24종·같은 명세 구성**, 동작은 박사·조수와 **같은 배열**(시아 S1~S15 = 박사 자리·오른쪽, 모아 M1~M16 = 조수 자리·왼쪽, 심판 3장·방청객 2장 포함, 모아 정장 M16).
- 기본형·벡터판(2026-11-11 생성): 벡터 `refs/original/sia_vector_base.png`·`moa_vector_base.png`, 표정 생성 원본 시트 `images/_sheets/expressions/`.
- 기본형(2026-11-11 생성): 설정 시트 `refs/original/sia_sheet.png`·`moa_sheet.png`, 8방향 `images/_sheets/interns_turnaround8.png`, 여섯 식구 단체 `images/_sheets/lab6_lineup.png`(주판봇 정본판).
- 미공개 X1~X3는 앞으로 들어올 식구의 자리입니다. 갤러리·동작 페이지·식구 명부에서 **🔒 버튼**을 눌러야 보입니다.
- 기본형 생성 순서·프롬프트: [`specs/interns/PROMPTS_base.md`](specs/interns/PROMPTS_base.md) · 동작: [`specs/motions/PROMPTS_interns.md`](specs/motions/PROMPTS_interns.md) · 미공개 규칙: [`specs/spares/README.md`](specs/spares/README.md)

> 하루와 세나는 같은 인물입니다. 기본 호칭은 "하루"이고, 방송·공연처럼 예명을 쓰는 맥락에서만 "세나"라고 부릅니다. 외형과 표정 세트는 같습니다.

## 폴더 구조

```
.
├─ index.html                  # 갤러리 (GitHub Pages 진입점)
├─ characters3d.html           # 3D 캐릭터 설정 화면
├─ chars3d/lab3d.js            # 3D 모델 모듈 (+ tools/ 렌더러)
├─ README.md
├─ images/
│  ├─ haru/        E01_joy.png … E24_shock.png
│  ├─ doctor/      …
│  ├─ jupanbot/  …
│  ├─ fruitfly/    …
│  └─ _sheets/     # 생성 원본 시트 (칸별로 자르기 전)
├─ specs/
│  ├─ README.md                # 공통 표정 ID 표, 연결 규칙
│  └─ {캐릭터}/
│     ├─ 00_character_core.md  # 이름·역할, 외형 고정값, 프롬프트 토큰
│     ├─ README.md             # 표정 24종 목록
│     ├─ expressions.json      # 자동화용 (프롬프트·네거티브·대사 포함)
│     └─ expressions/E01_joy.md … E24_shock.md
└─ refs/
   ├─ specs/jupanbot/00_character_core.md   # 세계관·캐릭터 설정서
   └─ original/                 # 원본 캐릭터 시트 7장
```

## 필살기 쇼케이스 (specials v1.0, 2026-11-30)

캐릭터 6명 × 필살기 3개 = **18개**. 동작 갤러리 [`motions.html#special`](motions.html#special) 맨 위에서 캐릭터를 골라 봅니다. 필살기마다 **필살기 화면**(한 장에 핵심 자세·궤적·충격 효과, 커맨드는 코드로 얹음)과 **동적 화면**(프레임 8장을 궤적 따라 움직이며 잔상·충격 효과)을 나란히 보여 줍니다. 랩타운 3층 추가수련실도 같은 엔진을 씁니다.

- 필살기 화면 그림: Genspark로 만들어 `images/specials/{캐릭터}/{ID}_showcase.webp`(1600×900)로 넣으면 페이지가 자동으로 바꿔 보여 줍니다. 그림이 없으면 프레임으로 합성한 임시 화면이 나옵니다.
- 18개 필살기 화면 그림이 모두 들어왔습니다(1360×768). 초파리 F4~F6·주판봇 R3~R5 필살기 동작 시트도 새로 만들어 프레임 48장으로 잘랐습니다(`specials/cut_sheet.py`). 동작 라이브러리는 시트 65장·프레임 512장이 되었습니다.
- 1.4 (2026-12-19): 회피 시트 D11(박사)·A11(하루)를 더해 시트 67장·프레임 528장. 동작 갤러리에 "이 동작을 쓰는 사이트" 섹션(첫 항목 [markov_player](https://adminmrobo.github.io/markov_player/))을 만들었습니다.
- 프롬프트: [`specs/specials/PROMPTS_specials.md`](specs/specials/PROMPTS_specials.md) · Genspark 대화별 요청문: [`specs/specials/requests/`](specs/specials/requests/) · 명세: [`specs/specials/README.md`](specs/specials/README.md)

## 동작·의상 라이브러리 (motion v1.1, 2026-11-08)

표정과 별도로, 여섯 캐릭터와 미공개 식구의 **전신 동작 시트 59장(프레임 464장)**을 더했습니다(시아 S1~S15 · 모아 M1~M16 · 미공개 X1A~X3A 포함). 갤러리: [`motions.html`](motions.html) · 명세: [`specs/motions/README.md`](specs/motions/README.md)

| 캐릭터 | 시트 | 동작 |
|---|---|---|
| 박사 | D1~D10 | 서기·걷기, 점프·돌진, 잽·가드·피격, 승리·KO, 필살기 3종(특이값 분해 참·브로드캐스트 웨이브·역전파 카운터), 의상 3종, 전투복·사이버 돌진·필살기 |
| 하루 | A1~A10 | 서기·걷기, 점프·돌진, 잽·가드·피격, 승리·KO, 필살기 3종(원-핫 연타·경사하강 킥·역전파 카운터), 의상 3종, 전투복·사이버 돌진·필살기 |
| 초파리 | F1~F3 | 심판: 대기·시작 신호, 좌우 판정, 무승부·의심 |
| 주판봇 | R1~R2 | 점수판: 대기·주판 계산, 환호·실망 |

```
images/_sheets/motion/{시트}_{who}.png     생성 원본 (Genspark)
images/motions/{캐릭터}/{시트}_fNN.webp    투명 배경 프레임
specs/motions/motions.json                시트·구간·보는 쪽·기준 프레임·프롬프트
specs/motions/PROMPTS.md, PROMPTS_v1.1.md  캐릭터별 생성 프롬프트
```

## 3D 캐릭터 설정 (lab3d v1.0, 2026-11-12)

전원(박사·하루·초파리·주판봇·시아·모아·모아 정장·미공개 X1~X3)을 **같은 축척의 3D 모델**로 세웠습니다. 3D 공장 같은 화면에 2D 정본과 어긋나지 않게 넣기 위한 것입니다.
설정 화면: [`characters3d.html`](characters3d.html) · 설정서: [`specs/3d/README.md`](specs/3d/README.md)

| 항목 | 내용 |
|---|---|
| 모델 | `chars3d/lab3d.js` — three.js 모듈. `createLab3D(THREE).build('doctor', {unit: 1.75})` 로 다른 3D 페이지에서 그대로 씀 |
| 이미지 벡터 | 캐릭터마다 8방향 × 2높이(눈높이 8° · 공장 시점 32°) + 포즈 8종 + 표정 3종 = 27장, 모두 270장 (`images/3d/`) |
| 시트 | `images/3d/_sheets/{slug}_3d_sheet.png`, 전원 라인업 `lab10_lineup_3d_e08.png`·`_e32.png` |
| 목록·설정값 | `specs/3d/views.json` (그림 한 장 = 한 줄), `specs/3d/characters3d.json` (키·팔레트·3D 고정값) |
| 다시 만들기 | `python3 chars3d/tools/render_views.py` |
| 2D 픽셀 턴어라운드 | 설정서 4절의 프롬프트 + 3D 시트를 참조 이미지로 |

## 3D 파츠 (v1.0, 2027-01-01)

하루·모아·시아·작화선생의 전신을 같은 이름의 2D 파츠와 3D 파츠로 나눈 구성표입니다. 화면: [`parts3d.html`](parts3d.html) · 목록: [`specs/parts3d/parts3d.json`](specs/parts3d/parts3d.json)

- 이 저장소에는 구성표(`images/parts3d/`)만 둡니다. 파츠 그림과 GLB 원본은 [drawing_lab_engine_part02의 asset-parts 브랜치](https://github.com/adminmrobo/drawing_lab_engine_part02/tree/asset-parts/asset_parts)에 있습니다.
- 다시 만들기: `python3 specs/parts3d/build.py <엔진 저장소의 asset_parts 폴더>`

## 1:1 연결 규칙

```
specs/{캐릭터}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터}/{ID}_{slug}.png
```

예: `specs/jupanbot/expressions/E19_sparkle_eyes.md` ↔ `images/jupanbot/E19_sparkle_eyes.png`

각 명세 MD의 맨 위 설정 블록에 `image_file`, `image_status`, `original_match`가 들어 있습니다.

## 공통 표정 ID

| 카테고리 | ID |
|---|---|
| 기본 감정 | E01 기쁨 · E02 슬픔 · E03 분노 · E04 놀람 · E05 두려움 · E06 혐오 |
| 업무 | E07 설명 · E08 안내 · E09 생각 · E10 확인 · E11 사과 · E12 응원 |
| 미묘한 감정 | **E13 기본(기준 이미지)** · E14 머쓱함 · E15 당황 · E16 뿌듯함 · E17 졸림 · E18 삐짐 |
| 코믹 과장 | E19 반짝눈 · E20 식은땀 · E21 폭포 눈물 · E22 뿔남 · E23 멍 · E24 충격 |

## 명세 MD 구성

1. 감정 의도 · 2. 사용 상황 · 3. 원본 대응
4. 부위별 지시 (캐릭터마다 항목이 다름. 예: 주판봇은 스크린 픽셀, 초파리는 겹눈 눈꺼풀)
5. 고정 항목 · 6. 대사 예시
7. **완성형 생성 프롬프트 (EN)**: 그대로 붙여 넣어 쓰면 됩니다
8. 네거티브 프롬프트 · 9. 금지 사항 · 10. 검수 체크리스트

## 새 이미지를 만들 때

1. 명세 7절의 프롬프트를 복사합니다 (`expressions.json`의 `prompt_en`도 같은 내용).
2. `refs/original/`의 해당 캐릭터 원본 시트와 `images/{캐릭터}/E13_neutral.png`를 참조 이미지로 함께 넣습니다.
3. 결과물은 명세의 `image_file` 경로에 같은 파일명으로 저장하고, `image_status`를 `approved` 등으로 업데이트합니다.

## 이미지 출처

| 구분 | 내용 |
|---|---|
| 원본 칸에서 잘라 냄 | 주판봇 9장 (`jupanbot_ref_genspark_v0.png`), 초파리 6장 (`fruitfly_sprites_6.png`). 갤러리에 "원본"으로 표시 |
| 신규 생성 | 나머지 81장. 원본 시트를 참조 이미지로 넣고 6칸 시트로 생성한 뒤 칸별로 잘라 냄 (`images/_sheets/`) |

## GitHub에 올리기

```bash
git init
git add .
git commit -m "Fruit Fly Lab expression library v1.1"
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

**GitHub Pages:** 저장소 **Settings → Pages → Branch: `main` / root**를 선택하면 `https://<USER>.github.io/<REPO>/`에서 갤러리가 열립니다. `.nojekyll`이 들어 있어 폴더명이 그대로 서비스됩니다.

> 로컬에서 `index.html`을 더블클릭하면 브라우저 보안 정책 때문에 JSON을 못 읽을 수 있습니다. 이때는 `python3 -m http.server`로 띄운 뒤 `http://localhost:8000`에서 여세요.

## 주의

이 시리즈는 교육용 코미디입니다. 주가·비트코인 관련 표현은 예측 기법을 설명하기 위한 연출일 뿐 투자 권유가 아닙니다. 실제 기업·코인 로고는 쓰지 않습니다.


## 헤어스타일 설정 스타일 가이드 (hair v1.2, 2026-11-30)
여성 캐릭터 **하루·시아·모아**에게만 적용하는 네 번째 축입니다(미공개 X1~X3 제외). 스타일 30종 = H00 정본 + H01~H29(하프 업·포니테일·땋기·트위스트·업스타일·액세서리), 캐릭터마다 앞·뒤 3/4 그림 한 쌍.
- 갤러리: `hair.html` · 명세: `specs/hair/README.md` · 설정값: `specs/hair/hair.json` · 프롬프트: `specs/hair/PROMPTS.md` (캐릭터당 시트 11장 + 선택 3×3 카탈로그)
- H를 정하지 않으면 H00(정본). 표정·동작·3D는 H00 기준 그대로입니다.
- 현재 상태: Genspark 시트 21장(`images/_sheets/hair/`)을 잘라 120장(`images/hair/{캐릭터}/H##_{slug}_front|back.png`, 512×512 투명) 반영. 상태 generated, 검수 후 approved.
- v1.1 추가: H20~H29 10종(울프컷·비대칭 단발·로우 메시 번·트위스트 업·투사이드 업·로우 트윈테일·루즈 드릴 트윈테일·브레이드 헤어밴드·피시테일 브레이드·하이 포니테일). 시트 12장(`{캐릭터}_hair_8~11`)을 잘라 60장 반영(generated). `hair.html`에 3×3 시트 보기(앞 그림 + 뒷모습 동그라미 + 이름 띠) 추가.
- v1.2: 페이지 이름을 '헤어스타일 설정 스타일 가이드'로 바꾸고, 가이드 형식 G1 설정 시트형·G2 변신 스케치형(캐릭터마다 2장)을 더함 — 그림 6장 반영.
- 번역·지식 색인: `specs/hair/i18n.json`으로 외국어판 6개가 스타일 이름·묶음·규칙·가이드를 자기 언어로 보여 줌. 지식 색인 노드 11 → 19개(가이드 G1·G2, 3×3 시트 보기, 짧은 머리, 시트 자르기, 열린 질문 1).

## 공장(제조업 특화) 복장·동작 벡터 (factory v1.0, 2026-11-14)
제조업 현장 장면을 위한 다섯 번째 축입니다. 복장 8종(U00 정본 + U01 현장 근무복 · U02 클린룸 방진복 · U03 고온 공정 보호구 · U04 설비 정비복 · U05 품질 검사복 · U06 생산 관리자 · U07 식품 위생복)과 동작 16종(P01 안전 구호 ~ P16 손 위생 점검, 키 포즈)을 여섯 식구(박사·하루·초파리·주판봇·시아·모아)에게 적용합니다. 미공개 X1~X3 제외.
- 갤러리: `factory.html` · 명세: `specs/factory/README.md` · 설정값: `specs/factory/factory.json` · 프롬프트: `specs/factory/PROMPTS.md` (캐릭터당 시트 3장, 모두 18장)
- U를 정하지 않으면 U00(정본). 기계 가까이에서는 긴 머리를 묶거나(헤어 H02·H17) 캡 안에 넣습니다.
- 현재 상태: Genspark 시트 18장을 잘라 144장 반영, **승인(approved, 2026-11-14)**, 자르기 `specs/factory/cut_sheets.py`. 검수 메모는 명세 README 5절.

## 확장 표정 E25 데헷 (2026-11-15)
하루·시아·모아에게만 주는 확장 표정입니다. 윙크 + 혀끝 + 고개 기울임이 공통이고, 손 동작은 성격에 맞춰 하루 V사인 · 시아 볼 콕 · 모아 주먹 '콩'.
- 정의: `specs/extensions/E25_teehee.md` · Genspark 지침: `specs/extensions/PROMPTS_E25_teehee.md`
- 명세: `specs/{haru,sia,moa}/expressions/E25_teehee.md` ↔ 그림 `images/{haru,sia,moa}/E25_teehee.png`
- 변형: 캐릭터마다 shy(수줍게)·playful(장난스럽게) 2장 추가 → `images/{캐릭터}/E25_teehee_shy.png`·`E25_teehee_playful.png`
- 현재 상태: 그림 9장(3명 × 기본·shy·playful) 반영, **승인(approved, 2026-11-15)**. 갤러리 '코믹 과장' 묶음에 나옵니다.

## 확장 표정 E26 흥 (2026-11-16 정의 · 2026-11-17 그림 6장 반영)
- 정의: `specs/extensions/E26_hmph.md` · Genspark 지침: `specs/extensions/PROMPTS_E26_hmph.md`
- 대상 하루·시아·모아, 기본 1장 + 변형 walkaway(돌아서 걷기, 치비 전신) 1장씩. 참고 캡처는 표정 요소만 글로 옮기고 첨부하지 않음.
- 명세: `specs/{haru,sia,moa}/expressions/E26_hmph.md`·`E26_hmph_walkaway.md` ↔ 그림 `images/{캐릭터}/E26_hmph.png`(1024×1024)·`E26_hmph_walkaway.png`(832×1248) · 상태 generated

## 시리즈 장면 그림 (scenes v1.0, 2026-11-16)
해설 시리즈의 표지·만화 컷·카드 썸네일처럼 식구들이 함께 나오는 장면 그림을 모으는 여섯 번째 축입니다. 첫 묶음은 **최적화 첫걸음**("혹시… 미분 좋아하세요?") 6장입니다 — 표지 2장, 프롤로그 3컷(하루·시아·모아), ahnboat.xyz 카드 썸네일 1장.
- 갤러리 페이지: [scenes.html](https://adminmrobo.github.io/fruitfly-lab-expressions/scenes.html) (표정 라이브러리 첫 화면의 "시리즈 장면 그림 →"에서 들어감)
- 그림: `images/scenes/optimization_first_step/fs_*.webp` · 생성 원본: `images/_sheets/scenes/optimization_first_step/fs_*.png`
- 명세: `specs/scenes/README.md` · 목록: `specs/scenes/scenes.json` · 프롬프트: `specs/scenes/PROMPTS_optimization_first_step.md`
- 말풍선은 그림에서 비워 두고 대사는 페이지에서 글자로 얹습니다. 패러디는 말투만 빌리고 다른 작품의 인물·의상은 쓰지 않습니다.
- 현재 상태: 6장 **승인(approved, 2026-11-16)**, 사용처 optimization_3d_map `first_step_1.html`·`first_step_2.html`.

## 폰 배경 셀카 3컷 (phone v1.5, 2026-11-27)
여성 캐릭터 **하루·시아·모아**의 세로 폰 배경(9:16) 3컷 만화입니다 — P1 만세 → P2 옆모습 놀람 → P3 셀카 브이 클로즈업. 캐릭터마다 **픽셀판 1장 + 벡터판 4장**(장비 옵션 G0 없음·G1 헤드셋·G2 마스크·G3 안전모), 모두 15장.
- 갤러리 페이지: [phone.html](https://adminmrobo.github.io/fruitfly-lab-expressions/phone.html)
- 그림: `images/phone/{캐릭터}/PH1_selfie3_{pixel|vector}[_G#_장비].png` (컷별 잘라 낸 그림 `PH1_p1~p3_…`)
- 명세: `specs/phone/README.md` · 설정값: `specs/phone/phone.json` · 프롬프트: `specs/phone/PROMPTS.md`
- 맨 위 12%는 잠금화면 시계 자리로 비우고, 대사는 그림에 넣지 않습니다. 참고 이미지는 컷 구성만 빌리고 그 작품 캐릭터의 요소는 쓰지 않습니다. 헤드셋은 일반 디자인(둥근 이어컵)이면 허용, 안전모는 공장 벡터 U01과 같은 노란 안전모.
- 현재 상태: 15장 **generated** (2026-11-19, 768×1360) + 컷 45장. P3 팔 3~4개였던 5장(하루 G0·G1·G2, 모아 G2·G3)은 2026-11-27 P3만 단독 재생성해 고침(`specs/phone/PROMPTS_p3_fix.md`, 원본 `images/_sheets/phone/p3_regen/`); 남은 선택 재생성 1장(모아 G1, 벡터판인데 픽셀풍) — 하루·모아 P3는 v1.3부터 삼각대 타이머 촬영

## 갤러리 가져오기 — 표정·포즈·설정 시트 (gallery_import v1.0, 2026-11-27)
연구실 식구 갤러리([ahnboat_lab_gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/))에서 이 라이브러리에 없는 그림을 골라 복사해 온 일곱 번째 축입니다. 표정 69장(`GX-E###`) · 포즈 26장(`GX-P###`) · 설정 시트 31장(`GX-S###`), 모두 126장. 3D 좌표용 자료(`GX-C###`)는 다음 묶음으로 추가 예정입니다.
- 갤러리 페이지: [gallery_import.html](https://adminmrobo.github.io/fruitfly-lab-expressions/gallery_import.html)
- 그림: `images/gallery_import/{expressions,poses,sheets}/*.webp` · 원본: `images/_sheets/gallery_import/…`
- 명세: `specs/gallery_import/README.md` · 목록: `specs/gallery_import/gallery_import.json` (원래 저장소·경로·콘텐츠·생성일·프롬프트 포함)
- 이미 있는 그림(같은 파일·크기나 배경만 다른 사본·같은 표정 ID)과 가져온 그림끼리의 중복은 빼고 가장 큰 원본만 남겼습니다.
- **v1.1 (2026-12-16)** [구조 먼저 그리기 연구실 17 · 감정 지도 편](https://adminmrobo.github.io/drawing_lab_17/)의 기본 표정 26(기쁨·놀람·분노·슬픔·싫음·두려움 + 몸 쓰기) 그림 152장을 표정(`GX-E070`~`GX-E221`)으로 더했습니다. 표정 작법서 쪽 79장을 배우로 다시 그린 쪽 배치 그림 79장과 가장 큰 얼굴을 옮긴 표정 카드 73장이며, 작화선생 그림이 처음 들어와 캐릭터 고르기에 '작화선생'을 더했습니다. 항목마다 `lab17`(감정 계열·항목·참고 쪽 번호)을 적었습니다. 그림은 GPT 이미지로 만들었습니다.

## 섬세한 감정 표현 (subtle v1.0, 2026-12-16)
구조 먼저 그리기 연구실 첫 편부터 drawing_lab_17까지, 그리고 캐릭터 × 인공지능 시리즈에서 표정·감정이 주인공인 그림 391장을 모았습니다. 감정 계열과 세기(약하게·보통·세게)로 나누고 배우별로 골라 볼 수 있습니다.
- 갤러리 페이지: [subtle.html](https://adminmrobo.github.io/fruitfly-lab-expressions/subtle.html) (7개 언어)
- 그림: `images/subtle/S###.webp` (긴 변 1000px). 원본 크기는 카드에서 원래 저장소로 연결
- 명세: `specs/subtle/README.md` · 목록: `specs/subtle/subtle.json` (계열·세기·배우·그림 설명·원래 저장소와 편·프롬프트)
- 계열별: 기쁨 107 · 놀람 46 · 분노 34 · 슬픔 45 · 싫음 13 · 두려움 15 · 섬세·복합 108 · 여러 감정 비교 23
- 갤러리 가져오기(GX-E###), 표정 라이브러리 E01~E24 사본, 옷 주름·포즈·장면·화풍·얼굴 구조 그림은 뺐습니다. 캐릭터 × 인공지능 시리즈는 표정이 주인공인 새 그림이 없어 이번 묶음에 들어오지 않았습니다.

## 캐릭터 설정 시트 (sheets v1.4, 2026-11-30)
한 식구를 여러 각도·표정·부위·화풍·옷으로 한 장에 모은 기준 그림입니다. 다른 해설에서 캐릭터를 같은 모습으로 다시 그릴 때 첨부합니다. **S1 기본 설정 시트**(전신 5각도·얼굴 5각도·표정 5·머리·이목구비·피부·신체 부위·일상 장면 5 — 하루·시아·모아·박사 × 벡터·3D·실사 코스프레판), **S2 레퍼런스·턴어라운드**(바디샷 4·앞옆뒤 3·표정 4·포즈 2, 여섯 식구), **S3 연대별 화풍 4분할**(80·90·2000·2010년대, 여섯 식구), **S4 외출복 프로필 카드**(창가 거실 + 전신 + 얼굴 인셋), **S5 흑백 만화·컬러 애니 표정 9분할**, **S6 컬러 애니 고운 얼굴·개그 얼굴 9분할**(S4~S6은 사람 모습 네 식구) — 모두 36장.
- 갤러리 페이지: [sheets.html](https://adminmrobo.github.io/fruitfly-lab-expressions/sheets.html)
- 그림: `images/sheets/{캐릭터}/SH1_ref_{vector|3d|photo}.webp` · `SH2_turnaround` · `SH3_eras` · `SH4_card` · `SH5_mix9` · `SH6_gag9` (원본 PNG `images/_sheets/sheets/`)
- 명세: `specs/sheets/README.md` · 설정값: `specs/sheets/sheets.json` · 프롬프트: `specs/sheets/PROMPTS.md` · Genspark 요청문: `specs/sheets/requests/R1~R5`
- 모든 식구는 20대 성인, 그림 안 글자·이름 없음(구획 이름은 페이지에서 얹음), 교복 느낌·노출 없음, 실사판은 가상의 성인 모델. 참고 양식 그림은 배치·구획만 빌리고 저장소에 넣지 않습니다.
- 현재 상태: 36장 **generated** (2026-11-30). 박사 S1 3D판은 성인 비율로 재생성해 교체, 남은 재생성 선택 2장(주판봇·초파리 S3, 연대 차이 약함). DB `v1.20`의 `sheet_vector` 탭. 외국어판 6개 언어(`sheets.{en,zh,ja,ru,uz,vi}.html`)와 지식 색인(`kg/pages/sheets.html.*`)이 붙어 있습니다.

## 상표 출원 시안 (trademark v1.1, 2026-11-30)
출원할 세 건 — **조수 하루**(도형 단독), **시아모아**(항상 세트, 듀오 1건), **AHNBOAT 연구선 심볼**(문자 `AHNBOAT`는 사람이 결합) — 의 Genspark 시안입니다. **최종 출원 후보 12장**(H-1~H-4 · D-1~D-4 · A-1~A-4: 컬러 기본 출원본·흑백 출원본·2도/단순화/배지·픽셀)과 그 앞 단계 **1차 시안 v2 9장**(1-A~1-D · 2-A~2-E)을 함께 둡니다. 카드마다 48×48(로고 32×32) 축소본·검수 메모·프롬프트가 붙습니다.
- 갤러리 페이지: [trademark.html](https://adminmrobo.github.io/fruitfly-lab-expressions/trademark.html)
- 그림: `images/trademark/{final,v2}/…/*.webp` (+ `_48.png`·`_32.png` 축소본) · 원본 PNG `images/_sheets/trademark/{final,v2}/`
- 명세: `specs/trademark/README.md` · 설정값: `specs/trademark/trademark.json` · 요청서: `specs/trademark/PROMPTS_final.md`·`PROMPTS_v2.md`
- 그림은 모두 시안입니다. 고른 안은 사람이 벡터로 다시 그리고 KIPRIS 선행 조사를 거쳐 하루 → 시아모아 → AHNBOAT 순서로 41류·개인 명의 출원합니다. DB `v1.21`의 `trademark_drafts` 탭. 외국어판은 아직 없습니다(한국어 원본만).

## 캐릭터 DB (엑셀, `db/`)
캐릭터·표정·동작·헤어·3D 벡터를 한 파일로 모은 DB입니다. 벡터가 바뀔 때마다 `db/fruitfly_character_db_v{판}_{날짜}.xlsx`를 **새 파일로 추가**하고, 이전 판은 지우지 않습니다. 판별 변경 내용은 `db/README.md`.

## 커밋 규칙
이 저장소의 커밋 작성자·커미터는 adminmrobo(sangsun.ahn@gmail.com) 한 명만 씁니다. 커밋 메시지에 다른 공동 작성자(Co-Authored-By) 줄을 넣지 않습니다.

---

<a id="en"></a>

# Fruit Fly Lab · Character Expression Library

A repository collecting **96 expression images** of the four characters from "Fruit Fly Lab", plus a **expression spec (MD)** one-to-one linked to each image.

- 4 characters × 24 shared expressions (E01–E24)
- Art style: 16-bit SNES-era pixel art
- Open `index.html` to view images, specs, and generation prompts right away in the gallery

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to a Korean page, if your browser language is supported, you're moved to that language edition. Opening a translated address keeps it as is.
- Append `?lang=en` (or similar) to the address to open that language directly.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions/index.vi.html) |
<!-- /i18n:langtable -->

## Character

| Height | Character | Alias · Role | Original expression → current |
|---|---|---|---|
| `haru` | **Haru** | Stage name **Sena** · Assistant (runs and records experiments) | 6 → 24 |
| `doctor` | **Doctor** | Professor · Commentator, judge, host | 2 → 24 |
| `jupanbot` | **AbaBot** | AbaBot · Rival B "Certain" | 9 → 24 |
| `fruitfly` | **Fruit Fly** | Fruit Fly Researcher · Rival A "Doubtful" | 6 → 24 |
| `sia` | **Sia** (No.005) | Maid intern · Judge and audience | Spec 24 · Images 24 |
| `moa` | **Moa** (No.006) | Maid intern · Audience and judge · Suit outfit | Spec 24 · Images 24 |
| `x1`·`x2`·`x3` | **Secret** (No.007–009) | Silhouette slots · visible only after pressing the button | Spec 24 each · Images 9 each (E13·E01·E03·E02·E04·E09·E16·E15·E24) |

### New family members (2026-11-11)
- Sia and Moa share the **same 24 expressions and spec structure** as Haru, and their motions follow the **same layout** as the Doctor and Assistant (Sia S1–S15 = Doctor's spot, right side; Moa M1–M16 = Assistant's spot, left side; includes 3 judge poses and 2 audience poses, plus Moa's suit M16).
- Base and vector versions (generated 2026-11-11): vector `refs/original/sia_vector_base.png`·`moa_vector_base.png`, original expression sheets `images/_sheets/expressions/`.
- Base version (generated 2026-11-11): reference sheets `refs/original/sia_sheet.png`·`moa_sheet.png`, 8-direction turnaround `images/_sheets/interns_turnaround8.png`, group portrait of all six `images/_sheets/lab6_lineup.png` (AbaBot canonical version).
- Secret X1–X3 are seats for family members who will join later. They become visible after pressing the **🔒 button** in the gallery, motion page, or family roster.
- Base generation order and prompts: [`specs/interns/PROMPTS_base.md`](specs/interns/PROMPTS_base.md) · Motions: [`specs/motions/PROMPTS_interns.md`](specs/motions/PROMPTS_interns.md) · Secret rules: [`specs/spares/README.md`](specs/spares/README.md)

> Haru and Sena are the same person. The default form of address is "Haru"; "Sena" is used only in contexts where the stage name applies, such as broadcasts or performances. Appearance and expression set are the same.

## Folder structure

```
.
├─ index.html                  # 갤러리 (GitHub Pages 진입점)
├─ characters3d.html           # 3D 캐릭터 설정 화면
├─ chars3d/lab3d.js            # 3D 모델 모듈 (+ tools/ 렌더러)
├─ README.md
├─ images/
│  ├─ haru/        E01_joy.png … E24_shock.png
│  ├─ doctor/      …
│  ├─ jupanbot/  …
│  ├─ fruitfly/    …
│  └─ _sheets/     # 생성 원본 시트 (칸별로 자르기 전)
├─ specs/
│  ├─ README.md                # 공통 표정 ID 표, 연결 규칙
│  └─ {캐릭터}/
│     ├─ 00_character_core.md  # 이름·역할, 외형 고정값, 프롬프트 토큰
│     ├─ README.md             # 표정 24종 목록
│     ├─ expressions.json      # 자동화용 (프롬프트·네거티브·대사 포함)
│     └─ expressions/E01_joy.md … E24_shock.md
└─ refs/
   ├─ specs/jupanbot/00_character_core.md   # 세계관·캐릭터 설정서
   └─ original/                 # 원본 캐릭터 시트 7장
```

## Special Move Showcase (specials v1.0, 2026-11-30)

6 characters × 3 special moves = **18 moves**. Choose a character at the top of the motion gallery [`motions.html#special`](motions.en.html#special). Each special move shows a **special move screen** (key pose, trajectory, and impact effect in one image, with commands overlaid in code) and a **dynamic screen** (8 frames moving along the trajectory with afterimage and impact effects) side by side. The Labtown 3F additional training room uses the same engine.

- Special move screen images: create with Genspark and place as `images/specials/{character}/{ID}_showcase.webp` (1600×900); the page will switch to them automatically. Without the image, a temporary screen composited from frames is shown.
- All 18 special move screen images have been added (1360×768). New motion sheets for the special moves F4–F6 of the fruit fly and R3–R5 of AbaBot were also created and sliced into 48 frames (`specials/cut_sheet.py`). The motion library now has 65 sheets and 512 frames.
- 1.4 (2026-12-19): Added dodge sheets D11 (Doctor) and A11 (Haru), bringing the total to 67 sheets and 528 frames. The motion gallery now has a "Sites using this motion" section (first entry [markov_player](https://adminmrobo.github.io/markov_player/)).
- Prompts: [`specs/specials/PROMPTS_specials.md`](specs/specials/PROMPTS_specials.md) · Per-conversation Genspark requests: [`specs/specials/requests/`](specs/specials/requests/) · Spec: [`specs/specials/README.md`](specs/specials/README.md)

## Motion and outfit library (motion v1.1, 2026-11-08)

Apart from expressions, we added **59 full-body motion sheets (464 frames)** for the six characters and the secret family members (including Sia S1–S15, Moa M1–M16, and secret X1A–X3A). Gallery: [`motions.html`](motions.en.html) · Spec: [`specs/motions/README.md`](specs/motions/README.md)

| Character | Sheet | Motion |
|---|---|---|
| Doctor | D1~D10 | Standing and walking, jump and dash, jab, guard and hit reaction, victory and KO, three special moves (singular value decomposition beam, broadcast wave, backpropagation counter), three outfits, combat suit, cyber dash, special move |
| Haru | A1~A10 | Standing and walking, jump and dash, jab, guard and hit reaction, victory and KO, three special moves (one-hot combo, gradient descent kick, backpropagation counter), three outfits, combat suit, cyber dash, special move |
| Fruit Fly | F1~F3 | Judge: waiting and start signal, left-right verdicts, draw and doubt |
| AbaBot | R1~R2 | Scoreboard: waiting and abacus calculation, cheering and disappointment |

```
images/_sheets/motion/{시트}_{who}.png     생성 원본 (Genspark)
images/motions/{캐릭터}/{시트}_fNN.webp    투명 배경 프레임
specs/motions/motions.json                시트·구간·보는 쪽·기준 프레임·프롬프트
specs/motions/PROMPTS.md, PROMPTS_v1.1.md  캐릭터별 생성 프롬프트
```

## 3D character settings (lab3d v1.0, 2026-11-12)

All members (Doctor, Haru, Fruit Fly, AbaBot, Sia, Moa, Moa suit, Secret X1–X3) were built as **3D models at the same scale**, so they fit into the 3D factory scene without clashing with the 2D canonical versions.
Settings screen: [`characters3d.html`](characters3d.en.html) · Settings doc: [`specs/3d/README.md`](specs/3d/README.md)

| Item | Content |
|---|---|
| Model | `chars3d/lab3d.js` — three.js module. Use it directly from other 3D pages via `createLab3D(THREE).build('doctor', {unit: 1.75})` |
| Image vectors | Per character: 8 directions × 2 heights (eye level 8° · factory view 32°) + 8 poses + 3 expressions = 27 images, 270 in total (`images/3d/`) |
| Sheet | `images/3d/_sheets/{slug}_3d_sheet.png`, full lineup `lab10_lineup_3d_e08.png`·`_e32.png` |
| Listing · settings values | `specs/3d/views.json` (one row per image), `specs/3d/characters3d.json` (height, palette, 3D fixed values) |
| Regenerating | `python3 chars3d/tools/render_views.py` |
| 2D pixel turnaround | The prompt from section 4 of the settings doc + the 3D sheet as a reference image |

## One-to-one linking rule

```
specs/{캐릭터}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터}/{ID}_{slug}.png
```

Example: `specs/jupanbot/expressions/E19_sparkle_eyes.md` ↔ `images/jupanbot/E19_sparkle_eyes.png`

The settings block at the top of each spec MD contains `image_file`, `image_status`, and `original_match`.

## Shared expression IDs

| Category | ID |
|---|---|
| Basic emotions | E01 Joy · E02 Sadness · E03 Anger · E04 Surprise · E05 Fear · E06 Disgust |
| Work | E07 Explain · E08 Guide · E09 Think · E10 Confirm · E11 Apologize · E12 Cheer on |
| Subtle emotions | **E13 Neutral (reference image)** · E14 Awkward · E15 Flustered · E16 Proud · E17 Sleepy · E18 Sulky |
| Comic exaggeration | E19 Sparkle eyes · E20 Cold sweat · E21 Waterfall tears · E22 Horned · E23 Dazed · E24 Shock |

## Spec MD structure

1. 1. Emotional intent · 2. Usage situations · 3. Original correspondence
4. Per-part instructions (items vary by character. E.g., AbaBot has screen pixels, Fruit Fly has compound eye lids)
5. Fixed items · 6. Dialogue examples
7. **Complete generation prompt (EN)**: paste as is to use
8. Negative prompt · 9. Prohibitions · 10. Review checklist

## When making new images

1. Copy the prompt from section 7 of the spec (`prompt_en` in `expressions.json` is the same content).
2. Attach the character's original sheet in `refs/original/` and `images/{character}/E13_neutral.png` together as reference images.
3. Save the result to the `image_file` path in the spec with the same file name, then update `image_status` to something like `approved`.

## Image sources

| Type | Content |
|---|---|
| Cut from original sheet | 9 AbaBot images (`jupanbot_ref_genspark_v0.png`), 6 Fruit Fly images (`fruitfly_sprites_6.png`). Marked as "original" in the gallery |
| Newly generated | The remaining 81 images. Generated as 6-panel sheets with the original sheet as a reference, then cut per panel (`images/_sheets/`) |

## Uploading to GitHub

```bash
git init
git add .
git commit -m "Fruit Fly Lab expression library v1.1"
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

**GitHub Pages:** select **Settings → Pages → Branch: `main` / root** and the gallery opens at `https://<USER>.github.io/<REPO>/`. A `.nojekyll` file is included so folder names are served as-is.

> Double-clicking `index.html` locally may fail to load the JSON due to browser security policy. In that case, start `python3 -m http.server` and open `http://localhost:8000`.

## Note

This series is educational comedy. Stock and Bitcoin references are staging to explain prediction techniques, not investment advice. Real company or coin logos are not used.


## Hairstyle Design Style Guide (hair v1.2, 2026-11-30)
A fourth axis applied only to the female characters **Haru, Sia, and Moa** (secret X1–X3 excluded). 30 styles = H00 canonical + H01–H29 (half-up, ponytail, braids, twists, updos, accessories), with a front and back-3/4 picture pair for each character.
- Gallery: `hair.html` · Spec: `specs/hair/README.md` · Settings: `specs/hair/hair.json` · Prompts: `specs/hair/PROMPTS.md` (11 sheets per character + optional 3×3 catalog)
- If no H is chosen, H00 (canonical) applies. Expressions, motions, and 3D stay based on H00.
- Current status: 120 images (`images/hair/{character}/H##_{slug}_front|back.png`, 512×512 transparent) cut from 21 Genspark sheets (`images/_sheets/hair/`) and applied. Status generated, approved after review.
- v1.1 addition: H20–H29, 10 styles (wolf cut, asymmetrical bob, low messy bun, twist up, two-side up, low twin tails, loose drill twin tails, braided headband, fishtail braid, high ponytail). Sheets 12 pictures (`{character}_hair_8~11`) sliced into 60 pictures applied (generated). Added a 3×3 sheet view to `hair.html` (front picture + back-view circle + name band).
- v1.2: Renamed the page to 'Hairstyle Design Style Guide', and added guide formats G1 (character design sheet) and G2 (transformation sketch) — two pictures per character — 6 pictures applied.
- Translations and knowledge index: `specs/hair/i18n.json` shows the style names, groups, rules, and guides in six foreign-language editions. Knowledge index nodes 11 → 19 (guides G1 and G2, 3×3 sheet view, short hair, sheet slicing, one open question).

## Factory (manufacturing-specific) outfit and motion vectors (factory v1.0, 2026-11-14)
The fifth axis, for manufacturing floor scenes. 8 outfits (U00 canonical + U01 field work uniform · U02 cleanroom gown · U03 high-heat process gear · U04 equipment maintenance suit · U05 quality inspection suit · U06 production manager · U07 food hygiene suit) and 16 motions (P01 safety call ~ P16 hand hygiene check, key poses), applied to the six family members (Doctor, Haru, Fruit Fly, AbaBot, Sia, Moa). Secret X1–X3 excluded.
- Gallery: `factory.html` · Spec: `specs/factory/README.md` · Settings: `specs/factory/factory.json` · Prompts: `specs/factory/PROMPTS.md` (3 sheets per character, 18 total)
- If no U is chosen, U00 (canonical) applies. Near machinery, long hair is tied up (hair H02·H17) or tucked under a cap.
- Current status: 144 images cut from 18 Genspark sheets and applied, **approved (2026-11-14)**. Cutting via `specs/factory/cut_sheets.py`. Review notes in section 5 of the spec README.

## Extended expression E25 Teehee (2026-11-15)
An extended expression given only to Haru, Sia, and Moa. Wink, tongue out, and head tilt are common; hand gestures match personality: Haru V-sign · Sia poking her cheek · Moa fist 'bonk'.
- Definition: `specs/extensions/E25_teehee.md` · Genspark instructions: `specs/extensions/PROMPTS_E25_teehee.md`
- Spec: `specs/{haru,sia,moa}/expressions/E25_teehee.md` ↔ image `images/{haru,sia,moa}/E25_teehee.png`
- Variants: 2 extra images per character, shy and playful → `images/{character}/E25_teehee_shy.png`·`E25_teehee_playful.png`
- Current status: 9 images (3 characters × base·shy·playful) applied, **approved (2026-11-15)**. Appears in the 'Comic exaggeration' group in the gallery.

## Extended expression E26 Hmph (defined 2026-11-16 · 6 images applied 2026-11-17)
- Definition: `specs/extensions/E26_hmph.md` · Genspark instructions: `specs/extensions/PROMPTS_E26_hmph.md`
- Targets Haru, Sia, and Moa: one base image each plus one walkaway variant (walking away, chibi full body). Reference captures are described in words only for expression elements and are not attached.
- Spec: `specs/{haru,sia,moa}/expressions/E26_hmph.md`·`E26_hmph_walkaway.md` ↔ images `images/{character}/E26_hmph.png` (1024×1024)·`E26_hmph_walkaway.png` (832×1248) · status generated

## Series scene art (scenes v1.0, 2026-11-16)
The sixth axis gathers scene art where the family appears together, such as series covers, comic panels, and card thumbnails. The first batch is six pieces from **First Steps in Optimization** ("Do you like derivatives…?") — 2 covers, 3 prologue panels (Haru, Sia, Moa), and 1 card thumbnail for ahnboat.xyz.
- Gallery page: [scenes.html](https://adminmrobo.github.io/fruitfly-lab-expressions/scenes.en.html) (reached from "Series scene art →" on the Expression Library front page)
- Images: `images/scenes/optimization_first_step/fs_*.webp` · Generation originals: `images/_sheets/scenes/optimization_first_step/fs_*.png`
- Spec: `specs/scenes/README.md` · List: `specs/scenes/scenes.json` · Prompts: `specs/scenes/PROMPTS_optimization_first_step.md`
- Speech bubbles are left empty in the art, and dialogue is overlaid as text on the page. Parodies borrow only the tone; no characters or outfits from other works are used.
- Current status: 6 pieces **approved (2026-11-16)**, used in optimization_3d_map `first_step_1.html`·`first_step_2.html`.

## Phone background selfie, 3 panels (phone v1.5, 2026-11-27)
A 3-panel comic with vertical phone wallpaper (9:16) of the female characters **Haru, Sia, and Moa** — P1 cheering → P2 surprised side profile → P3 selfie close-up with a peace sign. Each character has **1 pixel version + 4 vector versions** (gear options: G0 none, G1 headset, G2 mask, G3 hard hat), 15 images in all.
- Gallery page: [phone.html](https://adminmrobo.github.io/fruitfly-lab-expressions/phone.en.html)
- Images: `images/phone/{character}/PH1_selfie3_{pixel|vector}[_G#_gear].png` (per-panel cuts `PH1_p1~p3_…`)
- Spec: `specs/phone/README.md` · Settings: `specs/phone/phone.json` · Prompts: `specs/phone/PROMPTS.md`
- The top 12% is left empty for the lock screen clock, and dialogue is not placed in the art. Reference images lend only panel composition; no elements of that work's characters are used. Headsets are allowed if of a generic design (round ear cups); hard hats must match the factory vector U01's yellow hard hat.
- Current status: 15 images **generated** (2026-11-19, 768×1360) + 45 panels. The 5 images where P3 had 3–4 arms (Haru G0·G1·G2, Moa G2·G3) were fixed on 2026-11-27 by regenerating P3 alone (`specs/phone/PROMPTS_p3_fix.md`, originals in `images/_sheets/phone/p3_regen/`); 1 optional regeneration remains (Moa G1, a vector version that came out pixel-style) — from v1.3, Haru's and Moa's P3 are shot on a tripod timer

## Gallery import — expression, pose, and settings sheets (gallery_import v1.0, 2026-11-27)
The seventh axis: images not in this library, picked from the Fruit Fly Lab family gallery ([ahnboat_lab_gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/)) and copied over. 69 expressions (`GX-E###`) · 26 poses (`GX-P###`) · 31 settings sheets (`GX-S###`), 126 in total. Data for 3D coordinates (`GX-C###`) will be added in a later batch.
- Gallery page: [gallery_import.html](https://adminmrobo.github.io/fruitfly-lab-expressions/gallery_import.en.html)
- Images: `images/gallery_import/{expressions,poses,sheets}/*.webp` · Originals: `images/_sheets/gallery_import/…`
- Spec: `specs/gallery_import/README.md` · List: `specs/gallery_import/gallery_import.json` (includes original repository, path, content, creation date, and prompts)
- Duplicates were removed — images already in the library (same file, same size, or background-only copies, same expression ID) and duplicates among the imported images — keeping only the largest original.
- **v1.1 (2026-12-16)** From the ["Draw the structure first" Lab 17 · Emotion Map episode](https://adminmrobo.github.io/drawing_lab_17/), 152 basic expression 26 pictures (joy, surprise, anger, sadness, disgust, fear + body movements) added as expressions (`GX-E070`–`GX-E221`). These are 79 actor-redrawn placement pictures from the expression-technique book and 73 expression cards that enlarge the largest face; the Sakka sensei pictures came in for the first time, so 'Sakka sensei' was added to the character selection. Each item records `lab17` (emotion family, item, and reference page number). The pictures were made with GPT image.

## Subtle Expressions (subtle v1.0, 2026-12-16)
391 pictures collected from the first "Draw the structure first" Lab episode through drawing_lab_17, plus those in the Character × AI series where expression and emotion are the focus. Grouped by emotion family and intensity (weak, medium, strong), and can be browsed by actor.
- Gallery page: [subtle.html](https://adminmrobo.github.io/fruitfly-lab-expressions/subtle.en.html) (7 languages)
- Pictures: `images/subtle/S###.webp` (long side 1000px). Click a card to link to the original repository for full-size images.
- Spec: `specs/subtle/README.md` · List: `specs/subtle/subtle.json` (family, intensity, actor, picture description, original repository and episode, prompt)
- By family: joy 107 · surprise 46 · anger 34 · sadness 45 · disgust 13 · fear 15 · subtle/mixed 108 · multi-emotion comparison 23
- Excluded: gallery imports (GX-E###), copies from the expression library E01–E24, and pictures on clothing folds, poses, scenes, art style, or face structure. The Character × AI series had no new pictures where expression is the focus, so none were included in this set.

## Character Design Sheets (sheets v1.4, 2026-11-30)
Reference pictures that gather one character's angles, expressions, parts, art styles, and outfits on a single sheet. Attach them when redrawing the character in the same look in other explanations. **S1 base design sheet** (full body 5 angles, face 5 angles, expression 5, head, eyes/nose/mouth, skin, body parts, everyday scene 5 — Doctor, Haru, Sia, Moa × vector, 3D, and real-photo cosplay versions), **S2 reference and turnaround** (body shots 4, front/side/back 3, expressions 4, poses 2; all six members), **S3 4-panel era art style comparison** (80s, 90s, 2000s, 2010s; all six members), **S4 outfit profile card** (window-side living room + full body + face inset), **S5 9-panel expression sheet mixing B&W manga and color anime**, **S6 9-panel color anime refined vs. gag faces** (S4–S6 are for four human-looking members) — 36 pictures total.
- Gallery page: [sheets.html](https://adminmrobo.github.io/fruitfly-lab-expressions/sheets.en.html)
- Pictures: `images/sheets/{character}/SH1_ref_{vector|3d|photo}.webp` · `SH2_turnaround` · `SH3_eras` · `SH4_card` · `SH5_mix9` · `SH6_gag9` (original PNGs in `images/_sheets/sheets/`)
- Spec: `specs/sheets/README.md` · Settings: `specs/sheets/sheets.json` · Prompts: `specs/sheets/PROMPTS.md` · Genspark request texts: `specs/sheets/requests/R1~R5`
- All members are adult characters in their 20s, with no text or names in the images (section labels are added on the page), no school-uniform feel or exposure, and the real-photo versions use fictional adult models. Reference-sheet images were used only for layout and panel structure and are not stored in the repository.
- Current status: 36 pictures **generated** (2026-11-30). The Doctor's S1 3D version was regenerated in adult proportions and replaced; two optional regenerations remain (AbaBot and fruit fly S3, weak era differences). DB `v1.20`, `sheet_vector` tab. Foreign-language editions in six languages (`sheets.{en,zh,ja,ru,uz,vi}.html`) and knowledge index (`kg/pages/sheets.html.*`) are attached.

## Trademark Application Drafts (trademark v1.1, 2026-11-30)
Genspark drafts for the three marks to be filed — **Assistant Haru** (shape only), **Sia & Moa** (always as a set, one duo filing), and the **AHNBOAT research ship emblem** (the letters `AHNBOAT` are combined by a person). The **12 final filing candidates** (H-1–H-4 · D-1–D-4 · A-1–A-4: color basic filing versions, black-and-white filing versions, two-color / simplified / badge / pixel versions) and the **9 first-round drafts v2** (1-A–1-D · 2-A–2-E) that came before them are shown together. Each card includes 48×48 (logo 32×32) thumbnails, review notes, and the prompt.
- Gallery page: [trademark.html](https://adminmrobo.github.io/fruitfly-lab-expressions/trademark.en.html)
- Pictures: `images/trademark/{final,v2}/…/*.webp` (+ `_48.png`·`_32.png` thumbnails) · original PNGs in `images/_sheets/trademark/{final,v2}/`
- Spec: `specs/trademark/README.md` · Settings: `specs/trademark/trademark.json` · Prompt sheets: `specs/trademark/PROMPTS_final.md`·`PROMPTS_v2.md`
- All pictures are drafts. The chosen design will be redrawn as a vector by a person, then searched through KIPRIS, and filed in the order Haru → Sia & Moa → AHNBOAT under Class 41 in an individual's name. DB `v1.21`, `trademark_drafts` tab. No foreign-language editions yet (Korean original only).

## Character DB (Excel, `db/`)
A single file gathering characters, expressions, motions, hair, and 3D vectors. Each time the vectors change, a **new file** is added as `db/fruitfly_character_db_v{version}_{date}.xlsx`, and previous versions are kept. Per-version changes are in `db/README.md`.

## Commit rules
All commits in this repository use a single author and committer: adminmrobo (sangsun.ahn@gmail.com). Do not add any other co-author (Co-Authored-By) lines to commit messages.

---

<a id="zh"></a>

# 果蝇研究室 · 角色表情库

收录「果蝇实验室」世界观中 4 名角色的 **96 张表情图**，以及与每张图一一对应的 **表情规格书（MD）**的仓库。

- 4 名角色 × 通用表情 24 种（E01~E24）
- 画风：16 位 SNES 时代像素画
- 打开 `index.html` 即可在画廊中直接查看图片、规格与生成提示词

## 语言

本系列提供韩语原版与 6 种外语版本。

- 切换方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为支持的语言，会切换到对应语言版。若以译文地址进入，则直接打开。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions/index.vi.html) |
<!-- /i18n:langtable -->

## 角色

| 身高 | 角色 | 别称 · 角色 | 原版表情 → 现在 |
|---|---|---|---|
| `haru` | **Haru** | 艺名 **Sena** · 助手（实验进行与记录） | 6 → 24 |
| `doctor` | **博士** | Professor · 讲解·裁判·主持 | 2 → 24 |
| `jupanbot` | **算盘宝** | 算盘宝 · 竞争者 B “确信” | 9 → 24 |
| `fruitfly` | **果蝇** | 果蝇研究员 · 对手 A“怀疑” | 6 → 24 |
| `sia` | **Sia**（No.005） | 女仆实习生 · 裁判、观众 | 规格 24 · 图片 24 |
| `moa` | **Moa**（No.006） | 女仆实习生 · 观众、裁判 · 正装 | 规格 24 · 图片 24 |
| `x1`·`x2`·`x3` | **未公开**（No.007~009） | 剪影槽位 · 需点击按钮才显示 | 各 24 项规格 · 各 9 张图（E13·E01·E03·E02·E04·E09·E16·E15·E24） |

### 新成员（2026-11-11）
- Sia、Moa 与 Haru 使用**同样的 24 种表情、同样的规格结构**，动作与博士、助手采用**同样的排布**（Sia S1~S15 = 博士位置·右侧，Moa M1~M16 = 助手位置·左侧，含裁判 3 张、观众 2 张，Moa 正装 M16）。
- 基础版与矢量版（2026-11-11 生成）：矢量 `refs/original/sia_vector_base.png`·`moa_vector_base.png`，表情生成原始图 `images/_sheets/expressions/`。
- 基础版（2026-11-11 生成）：设定图 `refs/original/sia_sheet.png`·`moa_sheet.png`，8 方向 `images/_sheets/interns_turnaround8.png`，六人合影 `images/_sheets/lab6_lineup.png`（算盘宝标准版）。
- 未公开 X1~X3 是未来新成员的位置。需在画廊、动作页或成员名册中点击 **🔒 按钮**才能看到。
- 基础版生成顺序与提示词：[`specs/interns/PROMPTS_base.md`](specs/interns/PROMPTS_base.md) · 动作：[`specs/motions/PROMPTS_interns.md`](specs/motions/PROMPTS_interns.md) · 未公开规则：[`specs/spares/README.md`](specs/spares/README.md)

> Haru 与 Sena 是同一人。默认称呼为“Haru”，仅在直播、演出等使用艺名的场合才称“Sena”。外形与表情组相同。

## 文件夹结构

```
.
├─ index.html                  # 갤러리 (GitHub Pages 진입점)
├─ characters3d.html           # 3D 캐릭터 설정 화면
├─ chars3d/lab3d.js            # 3D 모델 모듈 (+ tools/ 렌더러)
├─ README.md
├─ images/
│  ├─ haru/        E01_joy.png … E24_shock.png
│  ├─ doctor/      …
│  ├─ jupanbot/  …
│  ├─ fruitfly/    …
│  └─ _sheets/     # 생성 원본 시트 (칸별로 자르기 전)
├─ specs/
│  ├─ README.md                # 공통 표정 ID 표, 연결 규칙
│  └─ {캐릭터}/
│     ├─ 00_character_core.md  # 이름·역할, 외형 고정값, 프롬프트 토큰
│     ├─ README.md             # 표정 24종 목록
│     ├─ expressions.json      # 자동화용 (프롬프트·네거티브·대사 포함)
│     └─ expressions/E01_joy.md … E24_shock.md
└─ refs/
   ├─ specs/jupanbot/00_character_core.md   # 세계관·캐릭터 설정서
   └─ original/                 # 원본 캐릭터 시트 7장
```

## 必杀技展示 (specials v1.0, 2026-11-30)

6 名角色 × 必杀技 3 个 = **18 个**。在动作画廊 [`motions.html#special`](motions.zh.html#special) 顶部选择角色即可查看。每个必杀技都有**必杀技画面**（一张图展示核心姿势、轨迹与冲击效果，指令以代码叠加）与**动态画面**（8 帧沿轨迹运动，带残影与冲击效果）并列展示。拉普镇三层加练室也使用同一引擎。

- 必杀技画面图：用 Genspark 制作后放入 `images/specials/{角色}/{ID}_showcase.webp`（1600×900），页面会自动切换显示。若没有图，则显示由帧合成的临时画面。
- 18 个必杀技画面图已全部到位（1360×768）。果蝇 F4~F6 与算盘宝 R3~R5 的必杀技动作图集也已重新制作，并用 48 帧切割（`specials/cut_sheet.py`）。动作库现为图集 65 张、帧 512 张。
- 1.4 (2026-12-19)：新增闪避图集 D11（博士）与 A11（Haru），图集 67 张、帧 528 张。动作画廊新增“使用此动作的网站”一节（首项为 [markov_player](https://adminmrobo.github.io/markov_player/)）。
- 提示词：[`specs/specials/PROMPTS_specials.md`](specs/specials/PROMPTS_specials.md) · Genspark 各对话请求文：[`specs/specials/requests/`](specs/specials/requests/) · 规格：[`specs/specials/README.md`](specs/specials/README.md)

## 动作·服装库（motion v1.1，2026-11-08）

除表情外，还新增了六名角色与未公开成员的**全身动作图 59 张（帧 464 张）**（含 Sia S1~S15 · Moa M1~M16 · 未公开 X1A~X3A）。画廊：[`motions.html`](motions.zh.html) · 规格：[`specs/motions/README.md`](specs/motions/README.md)

| 角色 | 图 | 动作 |
|---|---|---|
| 博士 | D1~D10 | 站立·行走，跳跃·冲刺，出拳·防守·受击，胜利·KO，三种必杀（奇异值分解·广播波·反向传播反击），服装三种，战斗服·赛博冲刺·必杀 |
| 小夏 | A1~A10 | 站立·行走，跳跃·冲刺，出拳·防守·受击，胜利·KO，三种必杀（独热连击·梯度下降踢·反向传播反击），服装三种，战斗服·赛博冲刺·必杀 |
| 果蝇 | F1~F3 | 裁判：待机·开始信号，左右判定，平局·怀疑 |
| 算盘宝 | R1~R2 | 记分板：待机·算盘计算，欢呼·失望 |

```
images/_sheets/motion/{시트}_{who}.png     생성 원본 (Genspark)
images/motions/{캐릭터}/{시트}_fNN.webp    투명 배경 프레임
specs/motions/motions.json                시트·구간·보는 쪽·기준 프레임·프롬프트
specs/motions/PROMPTS.md, PROMPTS_v1.1.md  캐릭터별 생성 프롬프트
```

## 3D 角色设定（lab3d v1.0，2026-11-12）

将全员（博士、Haru、果蝇、算盘宝、Sia、Moa、Moa 正装、未公开 X1~X3）建为**同比例的 3D 模型**。目的是将其放入类似 3D 工厂的画面中而不与 2D 正本错位。
设定页面：[`characters3d.html`](characters3d.zh.html) · 设定书：[`specs/3d/README.md`](specs/3d/README.md)

| 项目 | 内容 |
|---|---|
| 模型 | `chars3d/lab3d.js` — three.js 模块。在其他 3D 页面中可直接使用 `createLab3D(THREE).build('doctor', {unit: 1.75})` |
| 图片矢量 | 每个角色 8 方向 × 2 高度（视线高 8° · 工厂视角 32°）+ 姿势 8 种 + 表情 3 种 = 27 张，共 270 张（`images/3d/`） |
| 图 | `images/3d/_sheets/{slug}_3d_sheet.png`，全员合影 `lab10_lineup_3d_e08.png`·`_e32.png` |
| 清单·设定值 | `specs/3d/views.json`（一张图 = 一行），`specs/3d/characters3d.json`（身高·配色·3D 固定值） |
| 重新生成 | `python3 chars3d/tools/render_views.py` |
| 2D 像素转面 | 设定书第 4 节的提示词 + 3D 图纸作为参考图 |

## 一一对应规则

```
specs/{캐릭터}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터}/{ID}_{slug}.png
```

例：`specs/jupanbot/expressions/E19_sparkle_eyes.md` ↔ `images/jupanbot/E19_sparkle_eyes.png`

每个规格 MD 顶部的设定块中包含 `image_file`、`image_status`、`original_match`。

## 通用表情 ID

| 类别 | ID |
|---|---|
| 基础情绪 | E01 喜悦 · E02 悲伤 · E03 愤怒 · E04 惊讶 · E05 恐惧 · E06 厌恶 |
| 工作 | E07 说明 · E08 引导 · E09 思考 · E10 确认 · E11 道歉 · E12 鼓励 |
| 细微情绪 | **E13 基础（基准图）** · E14 尴尬 · E15 慌张 · E16 得意 · E17 困倦 · E18 赌气 |
| 喜剧夸张 | E19 闪亮眼 · E20 冷汗 · E21 瀑布泪 · E22 犄角男 · E23 呆滞 · E24 震惊 |

## 规格 MD 结构

1. 1. 情绪意图 · 2. 使用场景 · 3. 原图对应
4. 分部位指示（各角色项目不同，例：算盘宝为屏幕像素，果蝇为复眼眼睑）
5. 固定项 · 6. 台词示例
7. **完整生成提示词（EN）**：直接粘贴即可使用
8. 负面提示词 · 9. 禁止事项 · 10. 审核清单

## 生成新图时

1. 复制规格第 7 节的提示词（`expressions.json` 中的 `prompt_en` 内容相同）。
2. 将 `refs/original/` 中该角色的原图和 `images/{角色}/E13_neutral.png` 一同作为参考图放入。
3. 生成结果保存到规格中 `image_file` 路径的同名文件，并将 `image_status` 更新为 `approved` 等。

## 图片来源

| 区分 | 内容 |
|---|---|
| 从原图画布中裁出 | 算盘宝 9 张（`jupanbot_ref_genspark_v0.png`），果蝇 6 张（`fruitfly_sprites_6.png`）。画廊中标为“原图” |
| 新生成 | 其余 81 张。以原图画布作为参考输入生成 6 格图，再逐格裁切（`images/_sheets/`） |

## 上传到 GitHub

```bash
git init
git add .
git commit -m "Fruit Fly Lab expression library v1.1"
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

**GitHub Pages：** 在仓库 **Settings → Pages → Branch: `main` / root** 中选择后，画廊可在 `https://<USER>.github.io/<REPO>/` 打开。包含 `.nojekyll`，文件夹名将原样提供服务。

> 在本地双击 `index.html` 时，由于浏览器安全策略可能无法读取 JSON。此时请使用 `python3 -m http.server` 启动后，访问 `http://localhost:8000`。

## 注意

本系列为教育用喜剧。股价、比特币相关表述仅为说明预测方法的演出，并非投资建议。不使用真实公司与币种的标志。


## 发型设定风格指南 (hair v1.2, 2026-11-30)
仅适用于女性角色 **Haru·西娅·茉雅**的第四个轴（未公开 X1~X3 除外）。风格共 30 种 = H00 正本 + H01~H29（半扎发·马尾·编发·扭转·盘发·配饰），每个角色各有前、后 3/4 图一对。
- 图库：`hair.html` · 规格：`specs/hair/README.md` · 设定值：`specs/hair/hair.json` · 提示词：`specs/hair/PROMPTS.md`（每角色设定表 11 张 + 可选 3×3 目录）
- 未指定 H 时使用 H00（正本）。表情、动作、3D 均以 H00 为基准。
- 当前状态：已将 Genspark 图纸 21 张（`images/_sheets/hair/`）裁切后，反映为 120 张（`images/hair/{角色}/H##_{slug}_front|back.png`，512×512 透明）。状态 generated，审核后改为 approved。
- v1.1 新增：H20~H29 共 10 种（狼尾短发·不对称短发·低位编发盘发·扭转盘发·双侧盘发·低双马尾·松散钻头双马尾·编织发箍·鱼骨辫·高马尾）。切分设定表 12 张（`{角色}_hair_8~11`），共反映 60 张（generated）。在 `hair.html` 中新增 3×3 设定表视图（前图 + 背面圆形放大 + 名字条）。
- v1.2：页面名称改为“发型设定风格指南”，并新增指南形式 G1 设定表式、G2 变身草图式（每个角色各 2 张）——共反映 6 张图。
- 翻译与知识索引：`specs/hair/i18n.json` 使外语版 6 种可以用各自语言显示风格名、分组、规则与指南。知识索引节点 11 → 19 个（指南 G1·G2、3×3 设定表视图、短发、设定表切分、待解决问题 1）。

## 工厂（制造业专用）服装·动作矢量（factory v1.0，2026-11-14）
这是面向制造业现场场景的第五个板块。服装 8 种（U00 正本 + U01 现场工作服 · U02 洁净室防尘服 · U03 高温工序防护装 · U04 设备维修服 · U05 质检服 · U06 生产管理者 · U07 食品卫生服）与动作 16 种（P01 安全口令 ~ P16 手部卫生检查，关键姿势）适用于六名成员（博士、Haru、果蝇、算盘宝、Sia、Moa）。不含未公开 X1~X3。
- 画廊：`factory.html` · 规格：`specs/factory/README.md` · 设定值：`specs/factory/factory.json` · 提示词：`specs/factory/PROMPTS.md`（每个角色 3 张图纸，共 18 张）
- 未指定 U 时使用 U00（正本）。靠近机器时把长发扎起来（发型 H02·H17）或收入帽子内。
- 当前状态：将 Genspark 图纸 18 张裁切后反映 144 张，**已批准（approved，2026-11-14）**，裁切脚本 `specs/factory/cut_sheets.py`。审核备注见规格 README 第 5 节。

## 扩展表情 E25 嘿嘿（2026-11-15）
仅提供给 Haru、Sia、Moa 的扩展表情。共同点是眨眼 + 吐舌尖 + 歪头，手部动作依性格区分：Haru 比 V 字、Sia 戳脸颊、Moa 拳头“咚”。
- 定义：`specs/extensions/E25_teehee.md` · Genspark 指南：`specs/extensions/PROMPTS_E25_teehee.md`
- 规格：`specs/{haru,sia,moa}/expressions/E25_teehee.md` ↔ 图片 `images/{haru,sia,moa}/E25_teehee.png`
- 变体：每个角色追加 shy（害羞）·playful（调皮）2 张 → `images/{角色}/E25_teehee_shy.png`·`E25_teehee_playful.png`
- 当前状态：已反映 9 张图（3 人 × 基础·shy·playful），**已批准（approved，2026-11-15）**。出现在画廊的“喜剧夸张”组中。

## 扩展表情 E26 哼（2026-11-16 定义 · 2026-11-17 反映 6 张图）
- 定义：`specs/extensions/E26_hmph.md` · Genspark 指南：`specs/extensions/PROMPTS_E26_hmph.md`
- 对象 Haru、Sia、Moa，各 1 张基础图 + 变体 walkaway（转身走，Q 版全身）1 张。参考截图只把表情要素转写成文字，不附上。
- 规格：`specs/{haru,sia,moa}/expressions/E26_hmph.md`·`E26_hmph_walkaway.md` ↔ 图片 `images/{角色}/E26_hmph.png`（1024×1024）·`E26_hmph_walkaway.png`（832×1248）· 状态 generated

## 系列场景画（scenes v1.0，2026-11-16）
这是收集解说系列的封面、漫画分镜、卡片缩略图等成员同框场景画的第六个板块。第一批为**最优化第一步**（“喜欢…导数吗？”）6 张 — 封面 2 张、序章 3 个分镜（Haru·Sia·Moa），ahnboat.xyz 卡片缩略图 1 张。
- 画廊页面：[scenes.html](https://adminmrobo.github.io/fruitfly-lab-expressions/scenes.zh.html)（从表情库首页的“系列场景画 →”进入）
- 图片：`images/scenes/optimization_first_step/fs_*.webp` · 生成原图：`images/_sheets/scenes/optimization_first_step/fs_*.png`
- 规格：`specs/scenes/README.md` · 清单：`specs/scenes/scenes.json` · 提示词：`specs/scenes/PROMPTS_optimization_first_step.md`
- 对话气泡在画面中留空，台词在页面中以文字叠加。戏仿只借用语气，不使用其他作品的人物与服装。
- 当前状态：6 张已**批准（approved，2026-11-16）**，使用位置 optimization_3d_map `first_step_1.html`·`first_step_2.html`。

## 手机背景自拍 3 格漫画（phone v1.5，2026-11-27）
女性角色 **Haru·西娅·茉雅** 的竖版手机背景（9:16）三格漫画 —— P1 万岁 → P2 侧脸惊讶 → P3 自拍比V特写。每位角色有 **像素版1张 + 矢量版4张**（装备选项 G0 无·G1 耳机·G2 口罩·G3 安全帽），共15张。
- 画廊页面：[phone.html](https://adminmrobo.github.io/fruitfly-lab-expressions/phone.zh.html)
- 图片：`images/phone/{角色}/PH1_selfie3_{pixel|vector}[_G#_装备].png`（按分镜裁出的图 `PH1_p1~p3_…`）
- 规格：`specs/phone/README.md` · 设定值：`specs/phone/phone.json` · 提示词：`specs/phone/PROMPTS.md`
- 顶部 12% 留作锁屏时钟位置，台词不放进画面。参考图只借用分镜构成，不使用该作品角色的元素。耳机允许普通设计（圆形耳罩），安全帽需与工厂矢量 U01 的黄色安全帽一致。
- 当前状态：15张 **generated**（2026-11-19，768×1360）+ 45张分镜。P3中原本有3~4条手臂的5张（Haru G0·G1·G2，茉雅 G2·G3）已于2026-11-27单独重新生成P3加以修正（`specs/phone/PROMPTS_p3_fix.md`，原稿 `images/_sheets/phone/p3_regen/`）；剩下1张可选重新生成（茉雅 G1，是矢量版却呈像素风）——Haru·茉雅的P3自v1.3起改为三脚架定时拍摄

## 导入画廊 — 表情·姿势·设定图（gallery_import v1.0，2026-11-27）
这是从实验室成员画廊（[ahnboat_lab_gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/)）中挑选、复制到本库的、本库没有的图片，第七个板块。表情 69 张（`GX-E###`）· 姿势 26 张（`GX-P###`）· 设定图 31 张（`GX-S###`），共 126 张。3D 坐标用资料（`GX-C###`）计划在下一批追加。
- 画廊页面：[gallery_import.html](https://adminmrobo.github.io/fruitfly-lab-expressions/gallery_import.zh.html)
- 图片：`images/gallery_import/{expressions,poses,sheets}/*.webp` · 原图：`images/_sheets/gallery_import/…`
- 规格：`specs/gallery_import/README.md` · 清单：`specs/gallery_import/gallery_import.json`（包含原仓库、路径、内容、生成日期、提示词）
- 已有图片（相同文件、尺寸或仅背景不同的副本、相同表情 ID）以及导入图片之间的重复已去除，仅保留最大的原图。
- **v1.1 (2026-12-16)** 将[《先画结构》研究室 17 · 情绪地图篇](https://adminmrobo.github.io/drawing_lab_17/)的基础表情 26（喜悦·惊讶·愤怒·悲伤·厌恶·恐惧 + 身体动作）共 152 张画作，作为表情（`GX-E070`~`GX-E221`）加入。表情作法书部分的 79 张经演员重绘的排版图 79 张，以及将最大脸部移至表情卡的 73 张。由于首次加入了美术老师的画作，角色选择中新增了“美术老师”。每项均标注了 `lab17`（情绪类别·项目·参考页码）。画作由 GPT 图像生成。

## 细腻的情绪表达 (subtle v1.0, 2026-12-16)
收集了从《先画结构》研究室第一篇到 drawing_lab_17，以及角色 × 人工智能系列中以表情·情绪为主角的画作共 391 张。按情绪类别与强度（弱·中·强）分类，并可按演员浏览。
- 图库页面：[subtle.html](https://adminmrobo.github.io/fruitfly-lab-expressions/subtle.zh.html)（7 种语言）
- 画作：`images/subtle/S###.webp`（长边 1000px）。原尺寸可从卡片链接到原仓库
- 规格：`specs/subtle/README.md` · 清单：`specs/subtle/subtle.json`（类别·强度·演员·画面说明·原仓库与篇目·提示词）
- 按类别：喜悦 107 · 惊讶 46 · 愤怒 34 · 悲伤 45 · 厌恶 13 · 恐惧 15 · 细腻·复合 108 · 多种情绪对比 23
- 已剔除图库导入（GX-E###）、表情图库 E01~E24 副本，以及服褶·姿势·场景·画风·脸部结构的画作。角色 × 人工智能系列中没有以表情为主角的新画，因此本次未收录。

## 角色设定表 (sheets v1.4, 2026-11-30)
将一位成员的多种角度·表情·部位·画风·服装汇集于一张图的基准画。在其他解说中重绘同一角色时附加使用。**S1 基础设定表**（全身5角度·面部5角度·表情5·头发·五官·皮肤·身体部位·日常场景5——博士·Haru·茉雅·西娅 × 矢量·3D·写实 cosplay 版）、**S2 参考·转身图**（身体特写4·前侧背3·表情4·姿势2，六名成员）、**S3 按年代画风4分格**（80·90·2000·2010年代，六名成员）、**S4 外出服档案卡**（窗边客厅 + 全身 + 面部插图）、**S5 黑白漫画·彩色动画表情9分格**、**S6 彩色动画精致脸·搞笑脸9分格**（S4~S6 为四名人物形象）——共36张。
- 图库页面：[sheets.html](https://adminmrobo.github.io/fruitfly-lab-expressions/sheets.zh.html)
- 画作：`images/sheets/{角色}/SH1_ref_{vector|3d|photo}.webp` · `SH2_turnaround` · `SH3_eras` · `SH4_card` · `SH5_mix9` · `SH6_gag9`（原始 PNG `images/_sheets/sheets/`）
- 规格：`specs/sheets/README.md` · 设定值：`specs/sheets/sheets.json` · 提示词：`specs/sheets/PROMPTS.md` · Genspark 请求文：`specs/sheets/requests/R1~R5`
- 所有成员均为 20 岁成年人，画中无文字·姓名（分区名称在页面上叠加），无校服感、无暴露，写实版为虚构的成年模特。参考版式图仅借用排版与分区，不存入仓库。
- 当前状态：36 张 **generated**（2026-11-30）。博士 S1 3D 版已按成人比例重新生成并替换，剩余可选重新生成 2 张（算盘宝·果蝇 S3，年代差异较弱）。数据库 `v1.20` 的 `sheet_vector` 标签页。已附带六种外语版（`sheets.{en,zh,ja,ru,uz,vi}.html`）与知识索引（`kg/pages/sheets.html.*`）。

## 商标申请草案 (trademark v1.1, 2026-11-30)
这是即将申请的三件——**助手 Haru**（仅图形）、**西娅·茉雅**（始终成对，二人为一件）、**AHNBOAT 研究船标志**（文字 `AHNBOAT` 由人工组合）——的 Genspark 草案。**最终申请候选 12 张**（H-1~H-4 · D-1~D-4 · A-1~A-4：彩色基础申请版·黑白申请版·双色/简化/徽章·像素）以及之前阶段的**第一稿 v2 共 9 张**（1-A~1-D · 2-A~2-E）一并收录。每张卡片附有 48×48（标志 32×32）缩略图、审核备注与提示词。
- 图库页面：[trademark.html](https://adminmrobo.github.io/fruitfly-lab-expressions/trademark.zh.html)
- 画作：`images/trademark/{final,v2}/…/*.webp`（+ `_48.png`·`_32.png` 缩略图）· 原始 PNG `images/_sheets/trademark/{final,v2}/`
- 规格：`specs/trademark/README.md` · 设定值：`specs/trademark/trademark.json` · 请求书：`specs/trademark/PROMPTS_final.md`·`PROMPTS_v2.md`
- 所有画作均为草案。选定的方案将由人工重新用矢量绘制，并经 KIPRIS 先行检索后，按 Haru → 西娅·茉雅 → AHNBOAT 顺序以第 41 类、个人名义申请。数据库 `v1.21` 的 `trademark_drafts` 标签页。外语版尚未制作（仅韩文原版）。

## 角色数据库（Excel，`db/`）
将角色、表情、动作、发型、3D 矢量汇总到一个文件中的数据库。每当矢量变更时，都会将 `db/fruitfly_character_db_v{版本}_{日期}.xlsx` **作为新文件追加**，旧版不删除。各版变更内容见 `db/README.md`。

## 提交规则
本仓库的提交作者和提交者只使用 adminmrobo（sangsun.ahn@gmail.com）一人。提交信息中不添加其他共同作者（Co-Authored-By）行。

---

<a id="ja"></a>

# ショウジョウバエ研究室 · キャラクター表情ライブラリ

「ショウジョウバエ研究室」の世界観のキャラクター4人の**表情画像96枚**と、画像一枚ずつに1:1で対応した**表情仕様書（MD）**を集めたリポジトリです。

- キャラクター4人 × 共通表情24種（E01〜E24）
- 画風: 16ビットSNES時代のピクセルアート
- `index.html`を開くと、ギャラリーで画像・仕様・生成プロンプトをすぐに見られます

## 言語

このシリーズは韓国語の原本と外国語版6種で読めます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版へ移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions/index.vi.html) |
<!-- /i18n:langtable -->

## キャラクター

| 身長 | キャラクター | 別名 · 役割 | 元の表情 → 現在 |
|---|---|---|---|
| `haru` | **ハル** | 芸名**セナ** · 助手（実験の進行・記録） | 6 → 24 |
| `doctor` | **博士** | Professor · 解説・審判・司会 | 2 → 24 |
| `jupanbot` | **アバボット** | アバボット · ライバルB「確信」 | 9 → 24 |
| `fruitfly` | **ショウジョウバエ** | ショウジョウバエ研究員 · ライバルA「疑い」 | 6 → 24 |
| `sia` | **シア**（No.005） | メイド・インターン · 審判・観客 | 仕様 24 · 画像 24 |
| `moa` | **モア**（No.006） | メイド・インターン · 観客・審判 · スーツ衣装 | 仕様 24 · 画像 24 |
| `x1`·`x2`·`x3` | **未公開**（No.007〜009） | シルエットの枠 · ボタンを押すと表示 | 仕様24ずつ · 画像9ずつ（E13・E01・E03・E02・E04・E09・E16・E15・E24） |

### 新しいメンバー（2026-11-11）
- シア・モアはハルと**同じ表情24種・同じ仕様構成**で、動作は博士・助手と**同じ配列**（シアS1〜S15 = 博士の位置・右側、モアM1〜M16 = 助手の位置・左側、審判3枚・観客2枚を含む、モアのスーツM16）。
- 基本形・ベクター版（2026-11-11生成）: ベクター `refs/original/sia_vector_base.png`・`moa_vector_base.png`、表情生成の元シート `images/_sheets/expressions/`。
- 基本形（2026-11-11生成）: 設定シート `refs/original/sia_sheet.png`・`moa_sheet.png`、8方向 `images/_sheets/interns_turnaround8.png`、6人の集合 `images/_sheets/lab6_lineup.png`（アバボットの正本版）。
- 未公開X1〜X3は、これから加わるメンバーの席です。ギャラリー・動作ページ・メンバー名簿で**🔒ボタン**を押すと見られます。
- 基本形の生成順・プロンプト: [`specs/interns/PROMPTS_base.md`](specs/interns/PROMPTS_base.md) · 動作: [`specs/motions/PROMPTS_interns.md`](specs/motions/PROMPTS_interns.md) · 未公開の規則: [`specs/spares/README.md`](specs/spares/README.md)

> ハルとセナは同じ人物です。基本の呼び方は「ハル」で、放送・公演のように芸名を使う文脈でだけ「セナ」と呼びます。外見と表情セットは同じです。

## フォルダ構成

```
.
├─ index.html                  # 갤러리 (GitHub Pages 진입점)
├─ characters3d.html           # 3D 캐릭터 설정 화면
├─ chars3d/lab3d.js            # 3D 모델 모듈 (+ tools/ 렌더러)
├─ README.md
├─ images/
│  ├─ haru/        E01_joy.png … E24_shock.png
│  ├─ doctor/      …
│  ├─ jupanbot/  …
│  ├─ fruitfly/    …
│  └─ _sheets/     # 생성 원본 시트 (칸별로 자르기 전)
├─ specs/
│  ├─ README.md                # 공통 표정 ID 표, 연결 규칙
│  └─ {캐릭터}/
│     ├─ 00_character_core.md  # 이름·역할, 외형 고정값, 프롬프트 토큰
│     ├─ README.md             # 표정 24종 목록
│     ├─ expressions.json      # 자동화용 (프롬프트·네거티브·대사 포함)
│     └─ expressions/E01_joy.md … E24_shock.md
└─ refs/
   ├─ specs/jupanbot/00_character_core.md   # 세계관·캐릭터 설정서
   └─ original/                 # 원본 캐릭터 시트 7장
```

## 必殺技ショーケース (specials v1.0, 2026-11-30)

キャラクター6人 × 必殺技3つ = **18個**。動作ギャラリー [`motions.html#special`](motions.ja.html#special) の一番上でキャラクターを選んで見ます。必殺技ごとに**必殺技の画面**（1枚に核となる姿勢・軌跡・衝撃エフェクト、コマンドはコードで重ねる）と**動きの画面**（フレーム8枚を軌跡に沿って動かし、残像・衝撃エフェクト）を並べて見せます。ラップタウン3階の追加修練室も同じエンジンを使います。

- 必殺技の画面の絵：Genspark で作って `images/specials/{キャラクター}/{ID}_showcase.webp`（1600×900）として入れると、ページが自動で差し替えて見せます。絵がなければ、フレームから合成した仮の画面が出ます。
- 18個の必殺技の画面の絵がすべて入りました（1360×768）。ショウジョウバエ F4～F6・アバボット R3～R5 の必殺技の動作シートも新たに作り、フレーム48枚に切り出しました（`specials/cut_sheet.py`）。動作ライブラリはシート65枚・フレーム512枚になりました。
- 1.4 (2026-12-19)：回避シート D11（博士）・A11（ハル）を加え、シート67枚・フレーム528枚。動作ギャラリーに「この動作を使うサイト」セクション（最初の項目 [markov_player](https://adminmrobo.github.io/markov_player/)）を作りました。
- プロンプト： [`specs/specials/PROMPTS_specials.md`](specs/specials/PROMPTS_specials.md) · Genspark の会話ごとの依頼文： [`specs/specials/requests/`](specs/specials/requests/) · 仕様： [`specs/specials/README.md`](specs/specials/README.md)

## 動作・衣装ライブラリ（motion v1.1、2026-11-08）

表情とは別に、6人のキャラクターと未公開のメンバーの**全身動作シート59枚（フレーム464枚）**を加えました（シアS1〜S15・モアM1〜M16・未公開X1A〜X3Aを含む）。ギャラリー: [`motions.html`](motions.ja.html) · 仕様: [`specs/motions/README.md`](specs/motions/README.md)

| キャラクター | シート | 動作 |
|---|---|---|
| 博士 | D1~D10 | 立ち・歩き、ジャンプ・突進、ジャブ・ガード・被弾、勝利・KO、必殺技3種（特異値分解の光・ブロードキャストの波・誤差逆伝播法のカウンター）、衣装3種、戦闘服・サイバー突進・必殺技 |
| ハル | A1~A10 | 立ち・歩き、ジャンプ・突進、ジャブ・ガード・被弾、勝利・KO、必殺技3種（ワンホットの連打・勾配降下のキック・誤差逆伝播法のカウンター）、衣装3種、戦闘服・サイバー突進・必殺技 |
| ショウジョウバエ | F1~F3 | 審判: 待機・開始の合図、左右の判定、引き分け・疑い |
| アバボット | R1~R2 | 得点板: 待機・そろばん計算、歓声・落胆 |

```
images/_sheets/motion/{시트}_{who}.png     생성 원본 (Genspark)
images/motions/{캐릭터}/{시트}_fNN.webp    투명 배경 프레임
specs/motions/motions.json                시트·구간·보는 쪽·기준 프레임·프롬프트
specs/motions/PROMPTS.md, PROMPTS_v1.1.md  캐릭터별 생성 프롬프트
```

## 3Dキャラクター設定（lab3d v1.0、2026-11-12）

全員（博士・ハル・ショウジョウバエ・アバボット・シア・モア・モアのスーツ・未公開X1〜X3）を**同じ縮尺の3Dモデル**で組みました。3D工場のような画面に、2Dの正本とずれずに入れるためです。
設定画面: [`characters3d.html`](characters3d.ja.html) · 設定書: [`specs/3d/README.md`](specs/3d/README.md)

| 項目 | 内容 |
|---|---|
| モデル | `chars3d/lab3d.js` — three.jsモジュール。`createLab3D(THREE).build('doctor', {unit: 1.75})` で他の3Dページからそのまま使えます |
| 画像ベクター | キャラクターごとに8方向 × 2つの高さ（目線8° · 工場の視点32°）+ ポーズ8種 + 表情3種 = 27枚、計270枚（`images/3d/`） |
| シート | `images/3d/_sheets/{slug}_3d_sheet.png`、全員のラインナップ `lab10_lineup_3d_e08.png`・`_e32.png` |
| 一覧・設定値 | `specs/3d/views.json`（絵一枚 = 一行）、`specs/3d/characters3d.json`（身長・パレット・3Dの固定値） |
| 作り直し方 | `python3 chars3d/tools/render_views.py` |
| 2Dピクセルのターンアラウンド | 設定書4節のプロンプト + 3Dシートを参照画像として |

## 1:1の対応規則

```
specs/{캐릭터}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터}/{ID}_{slug}.png
```

例: `specs/jupanbot/expressions/E19_sparkle_eyes.md` ↔ `images/jupanbot/E19_sparkle_eyes.png`

各仕様MDの一番上の設定ブロックに `image_file`・`image_status`・`original_match` が入っています。

## 共通表情ID

| カテゴリ | ID |
|---|---|
| 基本の感情 | E01 喜び · E02 悲しみ · E03 怒り · E04 驚き · E05 恐れ · E06 嫌悪 |
| 業務 | E07 説明 · E08 案内 · E09 考え中 · E10 確認 · E11 謝罪 · E12 応援 |
| 微妙な感情 | **E13 基本（基準の画像）** · E14 照れくささ · E15 動揺 · E16 得意げ · E17 眠気 · E18 すねる |
| コミカルな誇張 | E19 キラキラ目 · E20 冷や汗 · E21 滝の涙 · E22 角の怒り · E23 目を回す · E24 衝撃 |

## 表情仕様MDの構成

1. 感情の意図 · 2. 使用場面 · 3. 元の表情との対応
4. 部位ごとの指示（キャラクターごとに項目が違う。例: アバボットは画面のピクセル、ショウジョウバエは複眼のまぶた）
5. 固定項目 · 6. セリフの例
7. **完成形の生成プロンプト（EN）**: そのまま貼り付けて使えます
8. ネガティブプロンプト · 9. 禁止事項 · 10. 検収チェックリスト

## 新しい画像を作るとき

1. 仕様7節のプロンプトをコピーします（`expressions.json`の `prompt_en` も同じ内容）。
2. `refs/original/`の該当キャラクターの元シートと `images/{キャラクター}/E13_neutral.png` を参照画像として一緒に入れます。
3. 結果物は仕様の `image_file` のパスに同じファイル名で保存し、`image_status` を `approved` などに更新します。

## 画像の出所

| 区分 | 内容 |
|---|---|
| 元の紙面から切り出し | アバボット9枚（`jupanbot_ref_genspark_v0.png`）、ショウジョウバエ6枚（`fruitfly_sprites_6.png`）。ギャラリーで「元画像」と表示 |
| 新規生成 | 残りの81枚。元シートを参照画像にして6コマのシートを生成し、コマごとに切り出す（`images/_sheets/`） |

## GitHubへの公開

```bash
git init
git add .
git commit -m "Fruit Fly Lab expression library v1.1"
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

**GitHub Pages:** リポジトリの **Settings → Pages → Branch: `main` / root** を選ぶと、`https://<USER>.github.io/<REPO>/` でギャラリーが開きます。`.nojekyll` が入っているので、フォルダ名がそのまま配信されます。

> ローカルで `index.html` をダブルクリックすると、ブラウザのセキュリティ設定でJSONが読めないことがあります。その場合は `python3 -m http.server` で起動してから `http://localhost:8000` を開いてください。

## 注意

このシリーズは教育用のコメディです。株価・ビットコインに関する表現は、予測の手法を説明するための演出であり、投資の勧誘ではありません。実在の企業・コインのロゴは使っていません。


## ヘアスタイル設定スタイルガイド (hair v1.2, 2026-11-30)
女性キャラクター**ハル・シア・モア**だけに適用する4つ目の軸です（未公開 X1～X3 は除く）。スタイル30種 = H00 正本 + H01～H29（ハーフアップ・ポニーテール・三つ編み・ツイスト・アップスタイル・アクセサリー）。キャラクターごとに前・後ろ3/4の絵の組があります。
- ギャラリー： `hair.html` · 仕様： `specs/hair/README.md` · 設定値： `specs/hair/hair.json` · プロンプト： `specs/hair/PROMPTS.md`（キャラクターごとにシート11枚 + 任意の3×3カタログ）
- Hを指定しなければH00（正本）。表情・動作・3DはH00を基準にそのままです。
- 現在の状態: Gensparkのシート21枚（`images/_sheets/hair/`）を切り出し、120枚（`images/hair/{キャラクター}/H##_{slug}_front|back.png`、512×512・透過）を反映。状態はgenerated、検収後にapprovedへ。
- v1.1 追加：H20～H29 の10種（ウルフカット・非対称ボブ・ローメッシュお団子・ツイストアップ・ツーサイドアップ・ローツインテール・ルーズドリルツインテール・ブレイドのヘアバンド・フィッシュテールブレイド・ハイポニーテール）。シート12枚（`{キャラクター}_hair_8~11`）を切り出して60枚を反映（generated）。`hair.html` に 3×3 シートの表示（前の絵 + 後ろ姿の丸 + 名前の帯）を追加。
- v1.2：ページ名を「ヘアスタイル設定スタイルガイド」に変え、ガイド形式 G1 設定シート型・G2 変身スケッチ型（キャラクターごとに2枚）を追加 — 絵6枚を反映。
- 翻訳・知識索引： `specs/hair/i18n.json` で外国語版6つがスタイル名・まとまり・ルール・ガイドを自分の言語で表示。知識索引のノードは 11 → 19 個（ガイド G1・G2、3×3 シートの表示、短い髪、シートの切り出し、未解決の問い1）。

## 工場（製造業向け）の服・動作ベクター（factory v1.0、2026-11-14）
製造業の現場の場面のための5番目の軸です。服8種（U00 正本 + U01 現場の作業服 · U02 クリーンルームの防塵服 · U03 高温工程の保護具 · U04 設備整備服 · U05 品質検査服 · U06 生産管理者 · U07 食品衛生服）と動作16種（P01 安全の掛け声 〜 P16 手の衛生点検、キーポーズ）を、6人のメンバー（博士・ハル・ショウジョウバエ・アバボット・シア・モア）に適用します。未公開X1〜X3は除く。
- ギャラリー: `factory.html` · 仕様: `specs/factory/README.md` · 設定値: `specs/factory/factory.json` · プロンプト: `specs/factory/PROMPTS.md`（キャラクターごとにシート3枚、計18枚）
- Uを指定しなければU00（正本）。機械の近くでは髪をまとめる（ヘアH02・H17）かキャップに入れます。
- 現在の状態: Gensparkのシート18枚を切り出して144枚を反映、**承認済み（approved、2026-11-14）**、切り出しは `specs/factory/cut_sheets.py`。検収メモは仕様READMEの5節。

## 拡張表情E25 てへぺろ（2026-11-15）
ハル・シア・モアだけに与える拡張表情です。ウインク＋舌先＋首の傾げが共通で、手の動きは性格に合わせてハルはVサイン・シアは頬をツンと突く・モアはグーで「コン」。
- 定義: `specs/extensions/E25_teehee.md` · Genspark の指示: `specs/extensions/PROMPTS_E25_teehee.md`
- 仕様: `specs/{haru,sia,moa}/expressions/E25_teehee.md` ↔ 絵 `images/{haru,sia,moa}/E25_teehee.png`
- バリエーション: キャラクターごとに shy（照れて）・playful（いたずらっぽく）の2枚を追加 → `images/{キャラクター}/E25_teehee_shy.png`・`E25_teehee_playful.png`
- 現在の状態: 絵9枚（3人 × 基本・shy・playful）を反映、**承認済み（approved、2026-11-15）**。ギャラリーの「コミカルな誇張」の群に出ます。

## 拡張表情E26 ふん（2026-11-16定義・2026-11-17に絵6枚を反映）
- 定義: `specs/extensions/E26_hmph.md` · Genspark の指示: `specs/extensions/PROMPTS_E26_hmph.md`
- 対象はハル・シア・モア。基本1枚＋バリエーションwalkaway（後ろを向いて歩く、ちびキャラの全身）1枚ずつ。参考キャプチャは表情の要素だけ文章に移し、添付はしない。
- 仕様: `specs/{haru,sia,moa}/expressions/E26_hmph.md`・`E26_hmph_walkaway.md` ↔ 絵 `images/{キャラクター}/E26_hmph.png`（1024×1024）・`E26_hmph_walkaway.png`（832×1248） · 状態 generated

## シリーズシーン絵（scenes v1.0、2026-11-16）
解説シリーズの表紙・漫画のコマ・カードのサムネイルのように、メンバーが一緒に登場するシーン絵を集める第6の軸です。最初の一群は**最適化の第一歩**（「もしかして…微分好きですか？」）6枚です — 表紙2枚、プロローグ3コマ（ハル・シア・モア）、ahnboat.xyz のカードのサムネイル1枚。
- ギャラリーのページ: [scenes.html](https://adminmrobo.github.io/fruitfly-lab-expressions/scenes.ja.html)（表情ライブラリの最初の画面の「シリーズシーン絵 →」から入れます）
- 絵: `images/scenes/optimization_first_step/fs_*.webp` · 生成の元: `images/_sheets/scenes/optimization_first_step/fs_*.png`
- 仕様: `specs/scenes/README.md` · 一覧: `specs/scenes/scenes.json` · プロンプト: `specs/scenes/PROMPTS_optimization_first_step.md`
- 吹き出しは絵の中で空けておき、セリフはページで文字として重ねます。パロディは口調だけを借り、他作品の人物・衣装は使いません。
- 現在の状態: 6枚を**承認（approved、2026-11-16）**、使用先は optimization_3d_map の `first_step_1.html`・`first_step_2.html`。

## スマホ背景のセルフィー3コマ（phone v1.5、2026-11-27）
女性キャラクター**ハル・シア・モア**の縦型スマホ背景（9:16）の3コマ漫画です — P1 万歳 → P2 横顔で驚く → P3 セルフィーでピースのクローズアップ。キャラクターごとに**ピクセル版1枚＋ベクター版4枚**（装備オプションG0なし・G1 ヘッドセット・G2 マスク・G3 安全帽）、計15枚。
- ギャラリーのページ: [phone.html](https://adminmrobo.github.io/fruitfly-lab-expressions/phone.ja.html)
- 画像: `images/phone/{キャラクター}/PH1_selfie3_{pixel|vector}[_G#_装備].png`（カットごとの切り出し `PH1_p1~p3_…`）
- 仕様: `specs/phone/README.md` · 設定値: `specs/phone/phone.json` · プロンプト: `specs/phone/PROMPTS.md`
- 一番上の12%はロック画面の時計の場所として空け、セリフは絵に入れません。参考画像はカットの構成だけを借り、その作品のキャラクターの要素は使いません。ヘッドセットは一般的なデザイン（丸いイヤーカップ）なら可、安全帽は工場のベクターU01と同じ黄色の安全帽。
- 現在の状態：15枚 **generated**（2026-11-19、768×1360）＋カット45枚。P3で腕が3〜4本になっていた5枚（ハル G0・G1・G2、モア G2・G3）は、2026-11-27にP3だけを単独で再生成して修正した（`specs/phone/PROMPTS_p3_fix.md`、元データ `images/_sheets/phone/p3_regen/`）。残る任意の再生成は1枚（モア G1、ベクター版なのにピクセル調）。ハル・モアのP3はv1.3から三脚タイマー撮影

## ギャラリー取り込み — 表情・ポーズ・設定シート（gallery_import v1.0、2026-11-27）
研究室のメンバーのギャラリー（[ahnboat_lab_gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/)）から、このライブラリにない絵を選んでコピーしてきた7番目の軸です。表情69枚（`GX-E###`）・ポーズ26枚（`GX-P###`）・設定シート31枚（`GX-S###`）、計126枚。3D座標用の資料（`GX-C###`）は次の一群として追加予定です。
- ギャラリーのページ: [gallery_import.html](https://adminmrobo.github.io/fruitfly-lab-expressions/gallery_import.ja.html)
- 絵: `images/gallery_import/{expressions,poses,sheets}/*.webp` · 原本: `images/_sheets/gallery_import/…`
- 仕様: `specs/gallery_import/README.md` · 一覧: `specs/gallery_import/gallery_import.json`（元のリポジトリ・パス・内容・生成日・プロンプトを含む）
- 既にある絵（同じファイル・サイズや背景だけが違うコピー・同じ表情ID）と、取り込んだ絵同士の重複は除き、一番大きい原本だけを残しました。
- **v1.1 (2026-12-16)** [構造から描く研究室 17 · 感情マップ編](https://adminmrobo.github.io/drawing_lab_17/) の基本表情26（喜び・驚き・怒り・悲しみ・嫌悪・恐れ + 体の動き）の絵152枚を、表情（`GX-E070`～`GX-E221`）に加えました。表情の作法書側の79枚を俳優で描き直した配置の絵79枚と、もっとも大きな顔を移した表情カード73枚で、作画先生の絵が初めて入ったので、キャラクター選びに「作画先生」を加えました。項目ごとに `lab17`（感情の系統・項目・参照ページ番号）を書きました。絵は GPT 画像で作りました。

## 繊細な感情表現 (subtle v1.0, 2026-12-16)
「構造から描く」研究室の第1話から drawing_lab_17 まで、そして キャラクター × AI シリーズから表情・感情が主役の絵391枚を集めました。感情の系統と強さ（弱く・普通・強く）に分け、俳優ごとに選んで見られます。
- ギャラリーのページ： [subtle.html](https://adminmrobo.github.io/fruitfly-lab-expressions/subtle.ja.html)（7言語）
- 絵： `images/subtle/S###.webp`（長辺1000px）。原寸は、カードから元のリポジトリにつながります
- 仕様： `specs/subtle/README.md` · 一覧： `specs/subtle/subtle.json`（系統・強さ・俳優・絵の説明・元のリポジトリと話・プロンプト）
- 系統別： 喜び 107 · 驚き 46 · 怒り 34 · 悲しみ 45 · 嫌悪 13 · 恐れ 15 · 繊細・複合 108 · 複数の感情の比較 23
- ギャラリー取り込み（GX-E###）、表情ライブラリ E01～E24 の写し、服のしわ・ポーズ・場面・画風・顔の構造の絵は外しました。キャラクター × AI シリーズは、表情が主役の新しい絵がなかったので今回の束には入っていません。

## キャラクター設定シート (sheets v1.4, 2026-11-30)
一人の家族を、複数の角度・表情・部位・画風・服で1枚に集めた基準の絵です。別の解説でキャラクターを同じ姿で描き直すときに添付します。**S1 基本設定シート**（全身5角度・顔5角度・表情5・頭・目鼻口・肌・体のパーツ・日常シーン5 — ハル・シア・モア・博士 × ベクター・3D・実写のコスプレ版）、**S2 参照・ターンアラウンド**（ボディショット4・前横後ろ3・表情4・ポーズ2、6人の家族）、**S3 年代別の画風4分割**（80・90・2000・2010年代、6人の家族）、**S4 外出着のプロフィールカード**（窓際のリビング + 全身 + 顔のインセット）、**S5 白黒マンガ・カラーアニメの表情9分割**、**S6 カラーアニメの美しい顔・ギャグ顔の9分割**（S4～S6 は人の姿の4人の家族）— すべて36枚。
- ギャラリーのページ： [sheets.html](https://adminmrobo.github.io/fruitfly-lab-expressions/sheets.ja.html)
- 絵： `images/sheets/{キャラクター}/SH1_ref_{vector|3d|photo}.webp` · `SH2_turnaround` · `SH3_eras` · `SH4_card` · `SH5_mix9` · `SH6_gag9`（元のPNG `images/_sheets/sheets/`）
- 仕様：`specs/sheets/README.md` · 設定値：`specs/sheets/sheets.json` · プロンプト：`specs/sheets/PROMPTS.md` · Genspark依頼文：`specs/sheets/requests/R1~R5`
- すべての家族は20代の大人、絵の中に文字・名前なし（区画の名前はページで重ねる）、制服っぽさ・露出なし、実写版は架空の大人のモデル。参考様式の絵は配置と区画だけ借り、リポジトリには入れません。
- 現在の状態：36枚が **generated**（2026-11-30）。博士 S1 の3D版は大人の比率で再生成して差し替え、残りの任意の再生成は2枚（モア・ショウジョウバエ S3、年代の違いが弱い）。DB `v1.20` の `sheet_vector` タブ。外国語版6言語（`sheets.{en,zh,ja,ru,uz,vi}.html`）と知識索引（`kg/pages/sheets.html.*`）が付いています。

## 商標出願案 (trademark v1.1, 2026-11-30)
出願する3件 — **助手ハル**（図形のみ）、**シアモア**（常にセット、デュオ1件）、**AHNBOAT研究船シンボル**（文字 `AHNBOAT` は人が組み合わせる）— の Genspark 案です。**最終出願候補12枚**（H-1～H-4 · D-1～D-4 · A-1～A-4：カラーの基本の出願版・白黒の出願版・2色/簡略化/バッジ・ピクセル）と、その前段階の **第1次案 v2 9枚**（1-A～1-D · 2-A～2-E）を併せて置きます。カードごとに 48×48（ロゴは32×32）の縮小版・検収メモ・プロンプトが付きます。
- ギャラリーのページ： [trademark.html](https://adminmrobo.github.io/fruitfly-lab-expressions/trademark.ja.html)
- 絵： `images/trademark/{final,v2}/…/*.webp`（+ `_48.png`・`_32.png` の縮小版）· 元のPNG `images/_sheets/trademark/{final,v2}/`
- 仕様： `specs/trademark/README.md` · 設定値： `specs/trademark/trademark.json` · 依頼書： `specs/trademark/PROMPTS_final.md`・`PROMPTS_v2.md`
- 絵はすべて案です。選んだ案は人がベクターで描き直し、KIPRIS の先行調査を経て ハル → シアモア → AHNBOAT の順に、第41類・個人名義で出願します。DB `v1.21` の `trademark_drafts` タブ。外国語版はまだありません（韓国語の原本のみ）。

## キャラクターDB（Excel、`db/`）
キャラクター・表情・動作・ヘア・3Dベクターを一つのファイルにまとめたDBです。ベクターが変わるたびに `db/fruitfly_character_db_v{版}_{日付}.xlsx` を**新しいファイルとして追加**し、前の版は消しません。版ごとの変更内容は `db/README.md`。

## コミットの規則
このリポジトリのコミット作成者・コミッターは adminmrobo（sangsun.ahn@gmail.com）の1名のみとします。コミットメッセージに他の共同作成者（Co-Authored-By）の行は入れません。

---

<a id="uz"></a>

# Fruit fly laboratoriyasi · personajlar ifodalar kutubxonasi

«Fruit fly laboratoriyasi» olamining 4 personaji uchun **96 ta ifoda rasmi** va har bir rasmga 1:1 bog‘langan **ifoda spetsifikatsiyasi (MD)** to‘plangan repozitoriy.

- 4 personaj × umumiy 24 ifoda (E01~E24)
- Uslub: 16-bit SNES davri piksel san’ati
- `index.html` ochilsa, galereyada rasm, spetsifikatsiya va generatsiya promptlarini darhol ko‘rish mumkin

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet el tilida ko‘rilishi mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovchidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirilganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shilsa, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Til nusxasi fayli `nom.til_kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/fruitfly-lab-expressions/index.vi.html) |
<!-- /i18n:langtable -->

## Personaj

| Bo‘y | Personaj | Taxallus · rol | Asl ifoda → hozirgi |
|---|---|---|---|
| `haru` | **Haru** | Sahna nomi **Sena** · yordamchi (tajriba olib borish, yozish) | 6 → 24 |
| `doctor` | **Doktor** | Professor · tushuntiruvchi, hakam, aparchi | 2 → 24 |
| `jupanbot` | **AbaBot** | AbaBot · raqib B «ishonch» | 9 → 24 |
| `fruitfly` | **Meva pashshasi** | Meva pashshasi tadqiqotchisi · raqib A «shubha» | 6 → 24 |
| `sia` | **Sia** (No.005) | Meyd stajyor · hakam, tomoshabin | Spetsifikatsiya 24 · rasm 24 |
| `moa` | **Moa** (No.006) | Meyd stajyor · tomoshabin, hakam · rasmiy kiyim | Spetsifikatsiya 24 · rasm 24 |
| `x1`·`x2`·`x3` | **Sir** (No.007~009) | Siluet o‘rinlari · tugmani bosganda ko‘rinadi | Har biri spetsifikatsiya 24 · rasm 9 (E13·E01·E03·E02·E04·E09·E16·E15·E24) |

### Yangi oila a’zolari (2026-11-11)
- Sia va Moa Haru bilan **bir xil 24 ifoda va bir xil spetsifikatsiya tuzilishi**ga ega; harakatlari Doktor va yordamchi bilan **bir xil tartibda** (Sia S1~S15 = Doktor o‘rni, o‘ngda; Moa M1~M16 = yordamchi o‘rni, chapda; 3 ta hakam va 2 ta tomoshabin rasmi bilan, Moa rasmiy kiyimi M16).
- Asosiy va vektor variant (2026-11-11 yaratilgan): vektor `refs/original/sia_vector_base.png`·`moa_vector_base.png`, ifoda manba varag‘i `images/_sheets/expressions/`.
- Asosiy variant (2026-11-11 yaratilgan): sozlama varag‘i `refs/original/sia_sheet.png`·`moa_sheet.png`, 8 yo‘nalish `images/_sheets/interns_turnaround8.png`, olti oila a’zosi guruh rasmi `images/_sheets/lab6_lineup.png` (AbaBot asosiy nusxasi).
- Ochilmagan X1~X3 kelajakda qo‘shiladigan oila a’zolari o‘rni. Galereya, harakatlar sahifasi va oila ro‘yxatida **🔒 tugma**ni bosganda ko‘rinadi.
- Asosiy variant yaratish tartibi va promptlari: [`specs/interns/PROMPTS_base.md`](specs/interns/PROMPTS_base.md) · harakatlar: [`specs/motions/PROMPTS_interns.md`](specs/motions/PROMPTS_interns.md) · ochilmagan qoidalar: [`specs/spares/README.md`](specs/spares/README.md)

> Haru va Sena — bir xil shaxs. Odatiy murojaat «Haru», faqat efir va chiqishlar kabi sahna nomi ishlatiladigan vaziyatda «Sena» deyiladi. Tashqi ko‘rinish va ifodalar to‘plami bir xil.

## Papka tuzilishi

```
.
├─ index.html                  # 갤러리 (GitHub Pages 진입점)
├─ characters3d.html           # 3D 캐릭터 설정 화면
├─ chars3d/lab3d.js            # 3D 모델 모듈 (+ tools/ 렌더러)
├─ README.md
├─ images/
│  ├─ haru/        E01_joy.png … E24_shock.png
│  ├─ doctor/      …
│  ├─ jupanbot/  …
│  ├─ fruitfly/    …
│  └─ _sheets/     # 생성 원본 시트 (칸별로 자르기 전)
├─ specs/
│  ├─ README.md                # 공통 표정 ID 표, 연결 규칙
│  └─ {캐릭터}/
│     ├─ 00_character_core.md  # 이름·역할, 외형 고정값, 프롬프트 토큰
│     ├─ README.md             # 표정 24종 목록
│     ├─ expressions.json      # 자동화용 (프롬프트·네거티브·대사 포함)
│     └─ expressions/E01_joy.md … E24_shock.md
└─ refs/
   ├─ specs/jupanbot/00_character_core.md   # 세계관·캐릭터 설정서
   └─ original/                 # 원본 캐릭터 시트 7장
```

## Maxsus zarba namoyishi (specials v1.0, 2026-11-30)

Personaj 6 ta × maxsus zarba 3 ta = **18 ta**. Harakat galereyasi [`motions.html#special`](motions.uz.html#special) tepasida personajni tanlab ko‘ring. Har bir maxsus zarba uchun **zarba ekrani** (bitta rasmda asosiy poza, trayektoriya, zarba effekti; buyruqlar kod orqali qo‘shiladi) va **dinamik ekran** (8 kadr trayektoriya bo‘ylab harakatlanadi, iz va zarba effekti bilan) yonma-yon ko‘rsatiladi. Laptown 3-qavat qo‘shimcha mashg‘ulot xonasi ham shu dvigatelni ishlatadi.

- Zarba ekrani rasmi: Genspark bilan yaratilib `images/specials/{personaj}/{ID}_showcase.webp` (1600×900) sifatida joylansa, sahifa uni avtomatik almashtiradi. Rasm bo‘lmasa, kadrlardan sun’iy ekran chiqadi.
- 18 ta maxsus zarba ekrani rasmi to‘liq keldi (1360×768). Meva pashshasi F4–F6 va hisoblagich bot R3–R5 maxsus zarba harakat varaqlari ham yangidan yaratilib 48 kadrga kesildi (`specials/cut_sheet.py`). Harakat kutubxonasi 65 varaq, 512 kadr bo‘ldi.
- 1.4 (2026-12-19): Qochish varaqlari D11 (doktor) va A11 (Haru) qo‘shildi — 67 varaq, 528 kadr. Harakat galereyasiga “Bu harakatdan foydalanadigan saytlar” bo‘limi qo‘shildi (birinchi element [markov_player](https://adminmrobo.github.io/markov_player/)).
- Prompt: [`specs/specials/PROMPTS_specials.md`](specs/specials/PROMPTS_specials.md) · Genspark suhbati bo‘yicha so‘rovlar: [`specs/specials/requests/`](specs/specials/requests/) · Spetsifikatsiya: [`specs/specials/README.md`](specs/specials/README.md)

## Harakatlar·kiyimlar kutubxonasi (motion v1.1, 2026-11-08)

Ifodalardan tashqari, olti personaj va ochilmagan oila a’zolari uchun **to‘liq tana harakatlar varag‘i 59 ta (464 kadr)** qo‘shildi (Sia S1~S15 · Moa M1~M16 · ochilmagan X1A~X3A ham kiradi). Galereya: [`motions.html`](motions.uz.html) · spetsifikatsiya: [`specs/motions/README.md`](specs/motions/README.md)

| Personaj | Varaq | Harakat |
|---|---|---|
| Doktor | D1~D10 | Turish·yurish, sakrash·hujum, zarba·himoya·zarba olish, g‘alaba·nokaut, 3 ta maxsus zarba (singulyar qiymat ajratish nuri · translyatsiya to‘lqini · teskari tarqalish qarshi hujumi), 3 ta kiyim, jangovar kiyim·kiber hujum·maxsus zarba |
| Haru | A1~A10 | Turish·yurish, sakrash·hujum, zarba·himoya·zarba olish, g‘alaba·nokaut, 3 ta maxsus zarba (one-hot ketma-ket zarba · gradiyent tushish tepishi · teskari tarqalish qarshi hujumi), 3 ta kiyim, jangovar kiyim·kiber hujum·maxsus zarba |
| Pashsha | F1~F3 | Hakam: kutish·start belgisi, chap-o‘ng hukm, durrang·shubha |
| AbaBot | R1~R2 | Hisob taxtasi: kutish·abakus hisobi, xursandchilik·umidsizlik |

```
images/_sheets/motion/{시트}_{who}.png     생성 원본 (Genspark)
images/motions/{캐릭터}/{시트}_fNN.webp    투명 배경 프레임
specs/motions/motions.json                시트·구간·보는 쪽·기준 프레임·프롬프트
specs/motions/PROMPTS.md, PROMPTS_v1.1.md  캐릭터별 생성 프롬프트
```

## 3D personaj sozlamalari (lab3d v1.0, 2026-11-12)

Hamma (Doktor·Haru·Meva pashshasi·AbaBot·Sia·Moa·Moa rasmiy·ochilmagan X1~X3) **bir xil masshtabdagi 3D modelda** yaratildi. Bu 3D zavod ko‘rinishiga 2D asl nusxa bilan mos holda qo‘yish uchun.
Sozlama ekrani: [`characters3d.html`](characters3d.uz.html) · sozlama hujjati: [`specs/3d/README.md`](specs/3d/README.md)

| Band | Mazmun |
|---|---|
| Model | `chars3d/lab3d.js` — three.js moduli. `createLab3D(THREE).build('doctor', {unit: 1.75})` tarzida boshqa 3D sahifalarda ham shu holda ishlatiladi |
| Rasm vektorlari | Har personaj uchun 8 yo‘nalish × 2 balandlik (ko‘z sathi 8° · zavod ko‘rinishi 32°) + 8 poza + 3 ifoda = 27 rasm, jami 270 (`images/3d/`) |
| Varaq | `images/3d/_sheets/{slug}_3d_sheet.png`, hamma uchun umumiy ro‘yxat `lab10_lineup_3d_e08.png`·`_e32.png` |
| Ro‘yxat·sozlama qiymatlari | `specs/3d/views.json` (bir rasm = bir qator), `specs/3d/characters3d.json` (bo‘y, palitra, 3D qat’iy qiymatlar) |
| Qayta yaratish | `python3 chars3d/tools/render_views.py` |
| 2D piksel burilish | Sozlama hujjatining 4-bo‘limidagi prompt + 3D varaq — mos rasm sifatida |

## 1:1 bog‘lanish qoidasi

```
specs/{캐릭터}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터}/{ID}_{slug}.png
```

Masalan: `specs/jupanbot/expressions/E19_sparkle_eyes.md` ↔ `images/jupanbot/E19_sparkle_eyes.png`

Har bir spetsifikatsiya MD faylining yuqori sozlama blokida `image_file`, `image_status`, `original_match` yozilgan.

## Umumiy ifoda ID’lari

| Kategoriya | ID |
|---|---|
| Asosiy his-tuyg‘ular | E01 quvonch · E02 qayg‘u · E03 g‘azab · E04 hayrat · E05 qo‘rquv · E06 jirkanch |
| Ish | E07 tushuntirish · E08 yo‘riqnoma · E09 o‘ylash · E10 tasdiqlash · E11 uzr · E12 dalda |
| Nozik his-tuyg‘ular | **E13 asosiy (asos rasmi)** · E14 uyalish · E15 chalkashlik · E16 mamnunlik · E17 uyquchanlik · E18 xafalik |
| Komik mubolag‘a | E19 yaltiragan ko‘z · E20 sovuq ter · E21 sel yosh · E22 shoxli g‘azab · E23 ko‘karish · E24 zarba |

## MD spetsifikatsiya tuzilishi

1. 1. His-tuyg‘u niyati · 2. Qo‘llanish holati · 3. Asl nusxa mosligi
4. Qism bo‘yicha ko‘rsatmalar (personajga qarab bandlar farq qiladi. Masalan: AbaBot — ekran pikseli, Meva pashshasi — murakkab ko‘z qovog‘i)
5. Qat’iy bandlar · 6. Gap namunalari
7. **Tayyor generatsiya prompti (EN)**: shunchaki nusxalab ishlatish mumkin
8. Negative prompt · 9. Taqiqlangan holatlar · 10. Tekshiruv ro‘yxati

## Yangi rasm yaratganda

1. Spetsifikatsiyaning 7-bo‘limidagi promptni nusxalang (`expressions.json`dagi `prompt_en` ham shu mazmun).
2. `refs/original/`dagi tegishli personaj asl varag‘i va `images/{personaj}/E13_neutral.png` ni mos rasm sifatida birga qo‘shing.
3. Natijani spetsifikatsiyadagi `image_file` yo‘liga shu fayl nomi bilan saqlang va `image_status`ni `approved` va hokazoga yangilang.

## Rasm manbalari

| Turi | Mazmun |
|---|---|
| Asl katakdan kesib olingan | AbaBot 9 ta (`jupanbot_ref_genspark_v0.png`), Meva pashshasi 6 ta (`fruitfly_sprites_6.png`). Galereyada «asl» deb belgilangan |
| Yangi yaratilgan | Qolgan 81 ta. Asl varaqni mos rasm sifatida qo‘shib 6 kataklik varaq yaratildi, so‘ng katakma-kat kesib olindi (`images/_sheets/`) |

## GitHub’ga yuklash

```bash
git init
git add .
git commit -m "Fruit Fly Lab expression library v1.1"
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

**GitHub Pages:** repozitoriyda **Settings → Pages → Branch: `main` / root** tanlansa, `https://<USER>.github.io/<REPO>/` da galereya ochiladi. `.nojekyll` bor, shuning uchun papka nomlari o‘zgarishsiz xizmat qiladi.

> Mahalliy holda `index.html`ni ikki marta bosib ochsangiz, brauzer xavfsizlik siyosati tufayli JSON o‘qilmasligi mumkin. Bunday holda `python3 -m http.server` bilan ishga tushirib, `http://localhost:8000` da oching.

## Ogohlantirish

Bu seriya — ta’limiy komediya. Aksiyalar va bitcoin bilan bog‘liq iboralar bashorat usullarini tushuntirish uchun sahna ko‘rinishi, investitsiyaga da’vat emas. Haqiqiy kompaniya va kripto logotiplari ishlatilmagan.


## Soch uslubi sozlamalari qo‘llanmasi (hair v1.2, 2026-11-30)
Faqat ayol personajlar **Haru, Sia, Moa** uchun to‘rtinchi o‘lchov (maxfiy X1–X3 bundan mustasno). Uslub 30 ta = H00 asosiy + H01–H29 (yarim yig‘ma, ot dumi, o‘rilgan, buralgan, yig‘ma uslub, aksessuarlar); har bir personaj uchun old va orqa 3/4 rasm juftligi.
- Galereya: `hair.html` · Spetsifikatsiya: `specs/hair/README.md` · Sozlama qiymatlari: `specs/hair/hair.json` · Prompt: `specs/hair/PROMPTS.md` (har bir personaj uchun varaq 11 ta + ixtiyoriy 3×3 katalog)
- H tanlanmasa, H00 (asosiy). Ifodalar, harakatlar va 3D H00 asosida o‘zgarishsiz qoladi.
- Joriy holat: Genspark 21 varag‘i (`images/_sheets/hair/`) kesilib 120 ta (`images/hair/{personaj}/H##_{slug}_front|back.png`, 512×512 shaffof) qo‘shildi. Holat generated, tekshiruvdan so‘ng approved.
- v1.1 qo‘shildi: H20–H29 10 ta (bo‘ri soch, nosimmetrik qisqa soch, past mesh bun, buralgan yig‘ma, ikki tomonga yig‘ma, past ikki dum, bo‘sh burama ikki dum, o‘rama bosh bandi, baliq dumi o‘rama, yuqori ot dumi). 12 ta varaq (`{personaj}_hair_8~11`) kesilib 60 ta joyga qo‘yildi (generated). `hair.html` ga 3×3 varaq ko‘rinishi (old rasm + orqa doira + ism) qo‘shildi.
- v1.2: sahifa nomi “Soch uslubi sozlamalari qo‘llanmasi” qilib o‘zgartirildi va qo‘llanma shakllari G1 sozlama varag‘i va G2 o‘zgarish eskizi (har bir personaj uchun 2 ta) qo‘shildi — 6 ta rasm joylandi.
- Tarjima va bilim indeksi: `specs/hair/i18n.json` orqali 6 ta chet el tilidagi nusxa uslub nomi, guruhlar, qoidalar va qo‘llanmani o‘z tilida ko‘rsatadi. Bilim indeksi tugunlari 11 → 19 ta (G1, G2 qo‘llanma, 3×3 varaq ko‘rinishi, qisqa soch, varaqni kesish, ochiq savol 1).

## Zavod (ishlab chiqarish sohasi uchun) kiyim·harakatlar vektorlari (factory v1.0, 2026-11-14)
Ishlab chiqarish sahnalari uchun beshinchi o‘q. 8 ta kiyim (U00 asosiy + U01 sex ish kiyimi · U02 toza xona kiyimi · U03 yuqori harorat himoya vositasi · U04 uskuna ta’mirlash kiyimi · U05 sifat nazorati kiyimi · U06 ishlab chiqarish menejeri · U07 oziq-ovqat gigiyenasi kiyimi) va 16 ta harakat (P01 xavfsizlik shioriga ~ P16 qo‘l gigiyenasi tekshiruvi, bosh pozalar) olti oila a’zosiga (Doktor, Haru, Meva pashshasi, AbaBot, Sia, Moa) qo‘llanadi. Ochilmagan X1~X3 bundan mustasno.
- Galereya: `factory.html` · spetsifikatsiya: `specs/factory/README.md` · qiymatlar: `specs/factory/factory.json` · promptlar: `specs/factory/PROMPTS.md` (personajga 3 varaq, jami 18)
- U tanlanmasa, U00 (asosiy). Mashina yonida uzun sochlar bog‘lanadi (soch H02·H17) yoki qalpoq ichiga yig‘iladi.
- Joriy holat: Genspark 18 varag‘i kesilib 144 ta qo‘shildi, **tasdiqlangan (approved, 2026-11-14)**, kesish `specs/factory/cut_sheets.py`. Tekshiruv izohlari spetsifikatsiya README’ning 5-bo‘limida.

## Kengaytirilgan ifoda E25 hiyqiriq (2026-11-15)
Faqat Haru·Sia·Moa uchun kengaytirilgan ifoda. Ko‘z qisish + til uchi + boshni egish umumiy, qo‘l harakati xarakterga mos: Haru — V belgisi · Sia — yonog‘ini bosish · Moa — mushtni «qo‘ng‘iz» qilish.
- Ta’rif: `specs/extensions/E25_teehee.md` · Genspark yo‘riqnomasi: `specs/extensions/PROMPTS_E25_teehee.md`
- Spetsifikatsiya: `specs/{haru,sia,moa}/expressions/E25_teehee.md` ↔ rasm `images/{haru,sia,moa}/E25_teehee.png`
- Variantlar: har personajga shy (uyalib) · playful (o‘ynoqi) 2 tadan qo‘shiladi → `images/{personaj}/E25_teehee_shy.png`·`E25_teehee_playful.png`
- Joriy holat: 9 ta rasm (3 kishi × asosiy·shy·playful) qo‘shildi, **tasdiqlangan (approved, 2026-11-15)**. Galereyaning «Komik mubolag‘a» guruhida chiqadi.

## Kengaytirilgan ifoda E26 hmph (2026-11-16 ta’riflangan · 2026-11-17 6 ta rasm qo‘shildi)
- Ta’rif: `specs/extensions/E26_hmph.md` · Genspark yo‘riqnomasi: `specs/extensions/PROMPTS_E26_hmph.md`
- Maqsad Haru·Sia·Moa, har biriga asosiy 1 rasm + walkaway (orqa qarab ketish, chibi to‘liq tana) 1 rasm. Havola suratlaridagi ifoda elementlari faqat matn bilan olingan, biriktirilmagan.
- Spetsifikatsiya: `specs/{haru,sia,moa}/expressions/E26_hmph.md`·`E26_hmph_walkaway.md` ↔ rasm `images/{personaj}/E26_hmph.png`(1024×1024)·`E26_hmph_walkaway.png`(832×1248) · holat generated

## Seriya sahna rasmlari (scenes v1.0, 2026-11-16)
Tushuntirish seriyasining muqovasi, komik kadrlari va karta miniatyuralari kabi oila a’zolari birga ko‘rinadigan sahna rasmlari to‘planadigan oltinchi o‘q. Birinchi to‘plam — **Optimallashtirishning birinchi qadami** («Balki… hosilani yoqtirasizmi?») 6 ta rasm — 2 muqova, 3 prolog kadr (Haru·Sia·Moa), ahnboat.xyz karta miniatyurasi 1 ta.
- Galereya sahifasi: [scenes.html](https://adminmrobo.github.io/fruitfly-lab-expressions/scenes.uz.html) (ifodalar kutubxonasining bosh sahifasidagi «Seriya sahna rasmlari →» orqali kiriladi)
- Rasmlar: `images/scenes/optimization_first_step/fs_*.webp` · yaratilgan asl nusxa: `images/_sheets/scenes/optimization_first_step/fs_*.png`
- Spetsifikatsiya: `specs/scenes/README.md` · ro‘yxat: `specs/scenes/scenes.json` · promptlar: `specs/scenes/PROMPTS_optimization_first_step.md`
- Nutq pufakchalari rasmda bo‘sh qoldiriladi, matn sahifada qo‘yiladi. Parodiyada faqat ohang olinadi, boshqa asarning qahramonlari va kiyimlari ishlatilmaydi.
- Joriy holat: 6 ta rasm **tasdiqlangan (approved, 2026-11-16)**, ishlatilish joyi optimization_3d_map `first_step_1.html`·`first_step_2.html`.

## Telefon foni selfi 3 kadr (phone v1.5, 2026-11-27)
Bu ayol qahramonlar **Haru, Sia va Moa**ning vertikal telefon fonidagi (9:16) 3 kadrli komiksi — P1 qoʻllarni koʻtarib hayqirish → P2 yon profilda hayratlanish → P3 selfi, V-belgi, yaqin plan. Har bir qahramon uchun **1 ta piksel versiya + 4 ta vektor versiya** (jihoz varianti: G0 yoʻq, G1 garnitura, G2 niqob, G3 dubulgʻa), jami 15 ta.
- Galereya sahifasi: [phone.html](https://adminmrobo.github.io/fruitfly-lab-expressions/phone.uz.html)
- Rasmlar: `images/phone/{personaj}/PH1_selfie3_{pixel|vector}[_G#_jihoz].png` (kadr bo‘yicha kesilgan `PH1_p1~p3_…`)
- Spetsifikatsiya: `specs/phone/README.md` · qiymatlar: `specs/phone/phone.json` · promptlar: `specs/phone/PROMPTS.md`
- Yuqori 12% qulf ekrani soati uchun bo‘sh qoldiriladi, gaplar rasmga kiritilmaydi. Havola rasm faqat kadr tuzilishini oladi, o‘sha asar personajining elementlari ishlatilmaydi. Quloqchin oddiy dizayn (dumaloq quloq qopqog‘i) bo‘lsa ruxsat, xavfsizlik kaskasi ishlab chiqarish vektori U01 bilan bir xil sariq kaska bo‘lishi kerak.
- Hozirgi holat: 15 ta **generated** (2026-11-19, 768×1360) + 45 ta kadr. P3da 3–4 ta qoʻli bor edi, shu sababli 5 ta rasm (Haru G0·G1·G2, Moa G2·G3) 2026-11-27 kuni faqat P3ni alohida qayta yaratib tuzatildi (`specs/phone/PROMPTS_p3_fix.md`, asl nusxa `images/_sheets/phone/p3_regen/`); qolgan ixtiyoriy qayta yaratish — 1 ta rasm (Moa G1, vektor versiya, lekin piksel uslubida) — Haru va Moaning P3 kadrlari v1.3 dan boshlab shtativ taymeri bilan suratga olinadi

## Galereyani import qilish — ifodalar·pozalar·sozlama varaqlari (gallery_import v1.0, 2026-11-27)
Ettinchi o‘q — oila galereyasi ([ahnboat_lab_gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/))dan bu kutubxonada yo‘q rasmlarni tanlab nusxalab olingan. Ifodalar 69 ta (`GX-E###`) · pozalar 26 ta (`GX-P###`) · sozlama varaqlari 31 ta (`GX-S###`), jami 126. 3D koordinatalar uchun material (`GX-C###`) keyingi to‘plamda qo‘shiladi.
- Galereya sahifasi: [gallery_import.html](https://adminmrobo.github.io/fruitfly-lab-expressions/gallery_import.uz.html)
- Rasmlar: `images/gallery_import/{expressions,poses,sheets}/*.webp` · asl nusxa: `images/_sheets/gallery_import/…`
- Spetsifikatsiya: `specs/gallery_import/README.md` · ro‘yxat: `specs/gallery_import/gallery_import.json` (asl repozitoriy, yo‘l, kontent, yaratilgan sana, prompt bilan)
- Mavjud rasmlar (bir xil fayl·o‘lcham yoki faqat fon farq qiladigan nusxalar·bir xil ifoda ID) va import qilinganlar orasidagi takrorlar olib tashlanib, eng katta asl nusxa qoldirildi.
- **v1.1 (2026-12-16)** [Avval tuzilmani chizish laboratoriya 17 · his-tuyg‘u xaritasi](https://adminmrobo.github.io/drawing_lab_17/) dagi asosiy ifoda 26 ta (quvonch, hayrat, g‘azab, qayg‘u, nafrat, qo‘rquv + tana harakati) 152 ta rasm ifoda (`GX-E070`~`GX-E221`) sifatida qo‘shildi. Ifoda qo‘llanmasidagi 79 ta rasm aktyorlar bilan qayta chizilgan joylashuv rasmlari va eng katta yuzi ko‘chirilgan 73 ta ifoda kartasi; rassom ustoz rasmlari birinchi marta kirgani uchun personaj tanlashga “Rassom ustoz” qo‘shildi. Har bir element uchun `lab17` (his-tuyg‘u guruhi · element · havola sahifa raqami) yozilgan. Rasmlar GPT Image bilan yaratilgan.

## Nozik his-tuyg‘u ifodasi (subtle v1.0, 2026-12-16)
“Avval tuzilmani chizish” laboratoriya birinchi sonidan drawing_lab_17 gacha va “Personaj × sun’iy intellekt” seriyasidan ifoda va his-tuyg‘u asosiy mavzu bo‘lgan 391 ta rasm yig‘ildi. His-tuyg‘u guruhi va darajasi (kuchsiz·o‘rtacha·kuchli) bo‘yicha bo‘lingan, aktyor bo‘yicha ko‘rish mumkin.
- Galereya sahifasi: [subtle.html](https://adminmrobo.github.io/fruitfly-lab-expressions/subtle.uz.html) (7 tilda)
- Rasmlar: `images/subtle/S###.webp` (uzun tomoni 1000px). Asl o‘lcham kartadan asl omborga havola orqali ko‘riladi.
- Spetsifikatsiya: `specs/subtle/README.md` · Ro‘yxat: `specs/subtle/subtle.json` (guruh, daraja, aktyor, rasm tavsifi, asl ombor va nashr, prompt)
- Guruhlar bo‘yicha: quvonch 107 · hayrat 46 · g‘azab 34 · qayg‘u 45 · nafrat 13 · qo‘rquv 15 · nozik·aralash 108 · bir nechta his-tuyg‘u solishtirish 23
- Galereyani import qilish (GX-E###), ifodalar kutubxonasi E01–E24 nusxalari, kiyim burishmalari, poza, sahna, uslub va yuz tuzilishi rasmlari chiqarib tashlandi. Personaj × sun’iy intellekt seriyasida ifoda asosiy mavzu bo‘lgan yangi rasm yo‘qligi sababli bu to‘plamga kirmadi.

## Personaj sozlama varaqlari (sheets v1.4, 2026-11-30)
Bir oila a’zosini turli burchak, ifoda, qism, uslub va kiyimda bitta varaqqa yig‘ilgan asosiy rasmlar. Boshqa sharhlarda personajni bir xil ko‘rinishda qayta chizishda biriktiriladi. **S1 asosiy sozlama varag‘i** (to‘liq gavda 5 burchak · yuz 5 burchak · ifoda 5 · bosh, yuz a’zolari, teri, tana qismlari, kundalik sahna 5 — Haru·Sia·Moa·doktor × vektor·3D·real kosplay), **S2 shablon va aylantirma** (tana rasmi 4 · old-yon-orqa 3 · ifoda 4 · poza 2, oltita oila a’zosi), **S3 davrlar uslubi 4 bo‘lakda** (80·90·2000·2010-yillar, oltita oila a’zosi), **S4 tashqi kiyim profil kartasi** (deraza yonidagi xona + to‘liq gavda + yuz inseti), **S5 qora-oq komik va rangli anime ifoda 9 bo‘lakda**, **S6 rangli anime nozik yuz va hazil yuzi 9 bo‘lakda** (S4–S6 inson ko‘rinishidagi to‘rt oila a’zosi) — jami 36 ta.
- Galereya sahifasi: [sheets.html](https://adminmrobo.github.io/fruitfly-lab-expressions/sheets.uz.html)
- Rasmlar: `images/sheets/{personaj}/SH1_ref_{vector|3d|photo}.webp` · `SH2_turnaround` · `SH3_eras` · `SH4_card` · `SH5_mix9` · `SH6_gag9` (asl PNG `images/_sheets/sheets/`)
- Spetsifikatsiya: `specs/sheets/README.md` · Sozlama qiymatlari: `specs/sheets/sheets.json` · Prompt: `specs/sheets/PROMPTS.md` · Genspark so‘rovlari: `specs/sheets/requests/R1~R5`
- Barcha oila a’zolari 20 yoshli kattalar; rasmda matn va ismlar yo‘q (bo‘lim nomlari sahifada qo‘shiladi), maktab formasi ko‘rinishi va ochiqlik yo‘q, real ko‘rinishdagi nusxa — virtual kattalar modeli. Namunaviy rasmlardan faqat joylashuv va bo‘limlar olingan, ombor ichiga qo‘yilmagan.
- Hozirgi holat: 36 ta **generated** (2026-11-30). Doktor S1 3D nusxasi kattalar nisbatida qayta yaratilib almashtirildi; qolgan ixtiyoriy qayta yaratish 2 ta (suv-jirafa Juvan·meva pashshasi S3 — davrlar farqi kam). DB `v1.20` dagi `sheet_vector` varag‘i. Chet tilidagi 6 ta sahifa (`sheets.{en,zh,ja,ru,uz,vi}.html`) va bilim indeksi (`kg/pages/sheets.html.*`) ulangan.

## Savdo belgisi arizasi loyihasi (trademark v1.1, 2026-11-30)
Patentga topshiriladigan uchta loyiha — **yordamchi Haru** (faqat shakl), **Sia va Moa** (har doim toʻplam, duet sifatida 1 ta ariza), **AHNBOAT tadqiqot kemasi belgisi** (`AHNBOAT` harflarini inson birlashtiradi) — ning Genspark variantlari. **Yakuniy topshiriq uchun 12 ta tasvir** (H-1~H-4 · D-1~D-4 · A-1~A-4: rangli asosiy nusxa, qora-oq nusxa, 2 rangli/soddalashtirilgan/nishon, piksel) va undan oldingi bosqich **1-bosqich variant v2 — 9 ta tasvir** (1-A~1-D · 2-A~2-E) ham shu yerda. Har bir kartada 48×48 (logo 32×32) kichraytirilgan nusxa, tekshiruv izohi va prompt bor.
- Galereya sahifasi: [trademark.html](https://adminmrobo.github.io/fruitfly-lab-expressions/trademark.uz.html)
- Rasmlar: `images/trademark/{final,v2}/…/*.webp` (+ `_48.png`·`_32.png` kichraytirilgan nusxalar) · asl PNG `images/_sheets/trademark/{final,v2}/`
- Spetsifikatsiya: `specs/trademark/README.md` · Sozlama qiymatlari: `specs/trademark/trademark.json` · So‘rovnomalar: `specs/trademark/PROMPTS_final.md`·`PROMPTS_v2.md`
- Barcha rasmlar loyiha. Tanlangan variant inson tomonidan vektor sifatida qayta chiziladi va KIPRIS oldindan qidiruvidan o‘tib Haru → Sia va Moa → AHNBOAT tartibida 41-sinf, shaxsiy nom bilan topshiriladi. DB `v1.21` dagi `trademark_drafts` varag‘i. Chet tilidagi nusxa hali yo‘q (faqat koreyscha asl nusxa).

## Personaj DB (Excel, `db/`)
Personaj·ifoda·harakat·soch·3D vektorlarini bitta faylga yig‘gan DB. Vektor o‘zgarganda `db/fruitfly_character_db_v{versiya}_{sana}.xlsx` **yangi fayl sifatida qo‘shiladi**, oldingi versiya o‘chirilmaydi. Versiyalar bo‘yicha o‘zgarishlar `db/README.md` da.

## Commit qoidasi
Ushbu repozitoriyada commit muallifi va committer faqat adminmrobo (sangsun.ahn@gmail.com) bo‘ladi. Commit xabarlariga boshqa hammualliflar (Co-Authored-By) qatorlarini qo‘shmaymiz.

---

<a id="ru"></a>

# Лаборатория дрозофил · библиотека выражений персонажей

Репозиторий с **96 изображениями выражений** 4 персонажей мира «Лаборатории дрозофил» и **спецификациями выражений (MD)**, каждая из которых соответствует одному изображению 1:1.

- 4 персонажа × 24 общих выражения (E01–E24)
- Стиль: пиксель-арт в духе 16-битной эпохи SNES
- Откройте `index.html`, и в галерее сразу будут видны изображения, спецификации и промпты генерации

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница переключается на соответствующую языковую версию. Если открыт адрес перевода, страница открывается как есть.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions/index.vi.html) |
<!-- /i18n:langtable -->

## Персонаж

| Рост | Персонаж | Прозвище · роль | Исходное выражение → текущее |
|---|---|---|---|
| `haru` | **Хару** | Сценическое имя **Сена** · ассистент (ведёт и записывает эксперименты) | 6 → 24 |
| `doctor` | **Доктор** | Professor · комментатор, судья, ведущий | 2 → 24 |
| `jupanbot` | **АбаБот** | АбаБот · соперник B «уверенность» | 9 → 24 |
| `fruitfly` | **Дрозофила** | Исследователь-дрозофила · соперник A «сомнение» | 6 → 24 |
| `sia` | **Сия** (№005) | Стажёр-горничная · судья, зритель | 24 описания · 24 изображения |
| `moa` | **Моа** (№006) | Стажёр-горничная · зритель, судья · деловой костюм | 24 описания · 24 изображения |
| `x1`·`x2`·`x3` | **Секрет** (№007–009) | Слоты силуэтов · видны после нажатия кнопки | По 24 описания · по 9 изображений (E13·E01·E03·E02·E04·E09·E16·E15·E24) |

### Новые члены семьи (2026-11-11)
- Сия и Моа имеют **те же 24 выражения и ту же структуру спецификаций, что и Хару**. Движения расставлены **так же, как у доктора и ассистента** (Сия S1–S15 = место доктора, справа; Моа M1–M16 = место ассистента, слева; включая 3 кадра судьи и 2 кадра зрителя, Моа в деловом костюме M16).
- Базовая форма · векторная версия (создана 2026-11-11): вектор `refs/original/sia_vector_base.png`, `moa_vector_base.png`, исходные сгенерированные листы выражений `images/_sheets/expressions/`.
- Базовая форма (создана 2026-11-11): листы настроек `refs/original/sia_sheet.png`, `moa_sheet.png`, 8 направлений `images/_sheets/interns_turnaround8.png`, групповое фото шестерых членов семьи `images/_sheets/lab6_lineup.png` (эталонная версия АбаБота).
- X1–X3 — места для будущих членов команды. Они видны только после нажатия **кнопки 🔒** в галерее, на странице движений или в списке команды.
- Порядок создания базовых версий и промпты: [`specs/interns/PROMPTS_base.md`](specs/interns/PROMPTS_base.md) · движения: [`specs/motions/PROMPTS_interns.md`](specs/motions/PROMPTS_interns.md) · правила секретных персонажей: [`specs/spares/README.md`](specs/spares/README.md)

> Хару и Сена — один и тот же человек. По умолчанию её зовут «Хару», а «Сена» используется только в контексте эфиров и выступлений, где нужен псевдоним. Внешность и набор выражений одинаковы.

## Структура папок

```
.
├─ index.html                  # 갤러리 (GitHub Pages 진입점)
├─ characters3d.html           # 3D 캐릭터 설정 화면
├─ chars3d/lab3d.js            # 3D 모델 모듈 (+ tools/ 렌더러)
├─ README.md
├─ images/
│  ├─ haru/        E01_joy.png … E24_shock.png
│  ├─ doctor/      …
│  ├─ jupanbot/  …
│  ├─ fruitfly/    …
│  └─ _sheets/     # 생성 원본 시트 (칸별로 자르기 전)
├─ specs/
│  ├─ README.md                # 공통 표정 ID 표, 연결 규칙
│  └─ {캐릭터}/
│     ├─ 00_character_core.md  # 이름·역할, 외형 고정값, 프롬프트 토큰
│     ├─ README.md             # 표정 24종 목록
│     ├─ expressions.json      # 자동화용 (프롬프트·네거티브·대사 포함)
│     └─ expressions/E01_joy.md … E24_shock.md
└─ refs/
   ├─ specs/jupanbot/00_character_core.md   # 세계관·캐릭터 설정서
   └─ original/                 # 원본 캐릭터 시트 7장
```

## Витрина коронных приёмов (specials v1.0, 2026-11-30)

6 персонажей × 3 приёма = **18**. Выберите персонажа в галерее движений [`motions.html#special`](motions.ru.html#special). Для каждого приёма показаны **экран приёма** (ключевая поза, траектория и эффект удара на одном изображении; команда накладывается кодом) и **динамический экран** (8 кадров, движущихся по траектории со следом и эффектом удара). Дополнительный тренировочный зал на 3 этаже «Лэптаун» использует тот же движок.

- Изображения экранов приёмов: создать в Genspark и сохранить в `images/specials/{персонаж}/{ID}_showcase.webp` (1600×900) — страница заменит временный экран автоматически. Если изображения нет, показывается временный экран, собранный из кадров.
- Все 18 изображений экранов приёмов добавлены (1360×768). Также созданы новые листы движений для коронных приёмов дрозофилы F4~F6 и АбаБота R3~R5, нарезаны на 48 кадров (`specials/cut_sheet.py`). Библиотека движений теперь: 65 листов, 512 кадров.
- 1.4 (2026-12-19): добавлены листы уклонения D11 (Доктор) и A11 (Хару) — всего 67 листов, 528 кадров. В галерее движений появился раздел «Сайты, использующие это движение» (первая запись — [markov_player](https://adminmrobo.github.io/markov_player/)).
- Промпты: [`specs/specials/PROMPTS_specials.md`](specs/specials/PROMPTS_specials.md) · Запросы Genspark по диалогам: [`specs/specials/requests/`](specs/specials/requests/) · Спецификация: [`specs/specials/README.md`](specs/specials/README.md)

## Библиотека движений и одежды (motion v1.1, 2026-11-08)

Помимо выражений, добавлены **59 листов полнофигурных движений (464 кадра)** для шести персонажей и секретных членов команды (включая Сия S1–S15, Моа M1–M16, X1A–X3A). Галерея: [`motions.html`](motions.ru.html) · спецификация: [`specs/motions/README.md`](specs/motions/README.md)

| Персонаж | Лист | Движение |
|---|---|---|
| Доктор | D1~D10 | Стойка и ходьба, прыжок и рывок, джеб, блок и получение удара, победа и нокаут, 3 коронных приёма (сингулярное разложение с вспышкой, волна бродкаста, контратака обратным распространением ошибки), 3 наряда, боевой костюм, кибер-рывок и коронный приём |
| Хару | A1~A10 | Стойка и ходьба, прыжок и рывок, джеб, блок и получение удара, победа и нокаут, 3 коронных приёма (серия one-hot, удар градиентным спуском, контратака обратным распространением ошибки), 3 наряда, боевой костюм, кибер-рывок и коронный приём |
| Дрозофила | F1~F3 | Судья: ожидание и сигнал старта, решения влево и вправо, ничья и сомнение |
| АбаБот | R1~R2 | Табло: ожидание, подсчёт на счётах, ликование и разочарование |

```
images/_sheets/motion/{시트}_{who}.png     생성 원본 (Genspark)
images/motions/{캐릭터}/{시트}_fNN.webp    투명 배경 프레임
specs/motions/motions.json                시트·구간·보는 쪽·기준 프레임·프롬프트
specs/motions/PROMPTS.md, PROMPTS_v1.1.md  캐릭터별 생성 프롬프트
```

## Настройки 3D-персонажей (lab3d v1.0, 2026-11-12)

Всех (доктор, Хару, Дрозофила, АбаБот, Сия, Моа, Моа в деловом костюме, секретные X1–X3) собрали как **3D-модели в одном масштабе**. Это нужно, чтобы вставлять их в 3D-сцены завода, не расходясь с эталонами 2D.
Страница настроек: [`characters3d.html`](characters3d.ru.html) · спецификация: [`specs/3d/README.md`](specs/3d/README.md)

| Пункт | Содержание |
|---|---|
| Модель | `chars3d/lab3d.js` — модуль three.js. `createLab3D(THREE).build('doctor', {unit: 1.75})` можно использовать без изменений на других 3D-страницах |
| Векторные изображения | У каждого персонажа 8 ракурсов × 2 высоты (уровень глаз 8° · взгляд с конвейера 32°) + 8 поз + 3 выражения = 27 изображений, всего 270 (`images/3d/`) |
| Лист | `images/3d/_sheets/{slug}_3d_sheet.png`, общий состав `lab10_lineup_3d_e08.png`, `_e32.png` |
| Список и значения настроек | `specs/3d/views.json` (одно изображение — одна строка), `specs/3d/characters3d.json` (рост, палитра и фиксированные 3D-значения) |
| Как пересоздать | `python3 chars3d/tools/render_views.py` |
| 2D пиксельный разворот | Промпт из раздела 4 спецификации + 3D-лист как референс |

## Правило связи 1:1

```
specs/{캐릭터}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터}/{ID}_{slug}.png
```

Пример: `specs/jupanbot/expressions/E19_sparkle_eyes.md` ↔ `images/jupanbot/E19_sparkle_eyes.png`

В верхнем блоке настроек каждого MD-файла указаны `image_file`, `image_status` и `original_match`.

## Общие ID выражений

| Категория | ID |
|---|---|
| Базовые эмоции | E01 радость · E02 грусть · E03 гнев · E04 удивление · E05 страх · E06 отвращение |
| Работа | E07 объяснение · E08 инструкция · E09 раздумье · E10 проверка · E11 извинение · E12 поддержка |
| Тонкие эмоции | **E13 базовое (эталон)** · E14 смущение · E15 растерянность · E16 довольство · E17 сонливость · E18 обида |
| Комический гротеск | E19 блестящие глаза · E20 капля пота · E21 водопад слёз · E22 рогатый гнев · E23 синяк · E24 шок |

## Состав MD-спецификации

1. 2. Ситуации использования · 1. Задача эмоции · 3. Соответствие исходнику
4. Указания по частям тела (у каждого персонажа свои пункты. Например, у АбаБота — пиксели экрана, у дрозофилы — веки фасеточных глаз)
5. Фиксированные пункты · 6. Примеры реплик
7. **Готовый промпт генерации (EN)**: можно вставить без изменений
8. Негативный промпт · 9. Запреты · 10. Чек-лист проверки

## При создании нового изображения

1. Скопируйте промпт из раздела 7 спецификации (то же содержимое есть в `prompt_en` в `expressions.json`).
2. Вместе с ним приложите исходный лист персонажа из `refs/original/` и `images/{персонаж}/E13_neutral.png` как референсы.
3. Результат сохраните в путь `image_file` из спецификации под тем же именем и обновите `image_status` на `approved` или другой статус.

## Источники изображений

| Категория | Содержание |
|---|---|
| Вырезано из исходного листа | 9 изображений АбаБота (`jupanbot_ref_genspark_v0.png`), 6 дрозофилы (`fruitfly_sprites_6.png`). В галерее отмечены как «оригинал» |
| Новая генерация | Остальные 81 изображение. Исходный лист подан как референс, генерируется лист 6 ячеек, затем разрезается по ячейкам (`images/_sheets/`) |

## Публикация на GitHub

```bash
git init
git add .
git commit -m "Fruit Fly Lab expression library v1.1"
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

**GitHub Pages:** выберите в репозитории **Settings → Pages → Branch: `main` / root**, и галерея откроется по адресу `https://<USER>.github.io/<REPO>/`. Файл `.nojekyll` позволяет отдавать папки без изменений.

> При двойном щелчке по `index.html` браузер может не загрузить JSON из-за политики безопасности. В таком случае запустите `python3 -m http.server` и откройте `http://localhost:8000`.

## Внимание

Эта серия — учебная комедия. Выражения, связанные с акциями и биткойном, показаны лишь для объяснения методов прогнозирования и не являются инвестиционной рекомендацией. Логотипы реальных компаний и монет не используются.


## Руководство по стилю причёсок (hair v1.2, 2026-11-30)
Четвёртая ось, применяемая только к женским персонажам **Хару, Сие и Моа** (закрытые X1~X3 не включены). 30 стилей = H00 эталон + H01~H29 (полупучок, хвост, косы, твист, пучок, аксессуары); для каждого персонажа — пара картинок спереди и сзади 3/4.
- Галерея: `hair.html` · Спецификация: `specs/hair/README.md` · Настройки: `specs/hair/hair.json` · Промпты: `specs/hair/PROMPTS.md` (11 листов на персонажа + опциональный каталог 3×3)
- Если H не выбран, используется H00 (эталон). Выражения, движения и 3D остаются как у H00.
- Текущий статус: из 21 листа Genspark (`images/_sheets/hair/`) вырезано и внесено 120 изображений (`images/hair/{персонаж}/H##_{slug}_front|back.png`, 512×512 с прозрачностью). Статус generated, после проверки — approved.
- v1.1: добавлены H20~H29 (волчья стрижка, асимметричное каре, низкий пучок с прядями, твист-пучок, двойной пучок, низкие хвостики, рассыпчатые низкие хвосты, коса-ободок, рыбья коса, высокий хвост). Листы 12 шт. (`{персонаж}_hair_8~11`) нарезаны, 60 изображений добавлены (generated). В `hair.html` добавлен вид каталога 3×3 (переднее фото + круг со спиной + полоса с именем).
- v1.2: страница переименована в «Руководство по стилю причёсок», добавлены форматы G1 (лист настроек) и G2 (эскиз перевоплощения), по 2 на персонажа — всего 6 изображений.
- Переводы и граф знаний: `specs/hair/i18n.json` даёт 6 переводов страницы, названий стилей, групп, правил и руководства. Узлы графа знаний 11 → 19 (руководство G1·G2, вид 3×3, короткие причёски, нарезка листов, открытый вопрос 1).

## Вектор заводской (специализированной для обрабатывающей промышленности) одежды и движений (factory v1.0, 2026-11-14)
Пятая ось для сцен производственного цеха. 8 нарядов (U00 эталон + U01 рабочая спецодежда · U02 стерильный комбинезон чистой комнаты · U03 защита для горячих процессов · U04 комбинезон для обслуживания оборудования · U05 одежда контролёра качества · U06 костюм менеджера производства · U07 санитарная одежда для пищевого производства) и 16 движений (P01 жест безопасности … P16 проверка гигиены рук, ключевые позы), применяются к шести членам команды (доктор, Хару, Дрозофила, АбаБот, Сия, Моа). X1–X3 исключены.
- Галерея: `factory.html` · спецификация: `specs/factory/README.md` · значения: `specs/factory/factory.json` · промпты: `specs/factory/PROMPTS.md` (3 листа на персонажа, всего 18)
- Если U не выбран, используется U00 (эталон). Рядом с машинами длинные волосы собирают (причёски H02·H17) или убирают под кепку.
- Текущий статус: нарезано 18 листов Genspark, принято 144 изображения, **одобрено (approved, 2026-11-14)**, нарезка `specs/factory/cut_sheets.py`. Заметки по проверке — в разделе 5 README спецификации.

## Расширенное выражение E25 «Дехэт» (2026-11-15)
Расширенное выражение только для Хару, Сия и Моа. Общее: подмигивание + кончик языка + наклон головы; жест рук под характер — у Хару знак V, у Сии щёчка-«бууп», у Моа кулак «бум».
- Определение: `specs/extensions/E25_teehee.md` · указания для Genspark: `specs/extensions/PROMPTS_E25_teehee.md`
- Спецификация: `specs/{haru,sia,moa}/expressions/E25_teehee.md` ↔ рисунок `images/{haru,sia,moa}/E25_teehee.png`
- Варианты: у каждого персонажа по 2 дополнительных — shy (смущённо) и playful (игриво): `images/{персонаж}/E25_teehee_shy.png`, `E25_teehee_playful.png`
- Текущий статус: учтено 9 изображений (3 персонажа × базовое, shy, playful), **одобрено (approved, 2026-11-15)**. Появляется в наборе галереи «Комичное преувеличение».

## Расширенное выражение E26 «Хмпф» (определено 2026-11-16 · 6 изображений добавлено 2026-11-17)
- Определение: `specs/extensions/E26_hmph.md` · указания для Genspark: `specs/extensions/PROMPTS_E26_hmph.md`
- Для Хару, Сии и Моа: 1 базовое изображение + по 1 варианту walkaway (уход, полная фигура в chibi). Референсные снимки передаются только описанием элементов выражения и не прикладываются.
- Спецификация: `specs/{haru,sia,moa}/expressions/E26_hmph.md`·`E26_hmph_walkaway.md` ↔ рисунок `images/{персонаж}/E26_hmph.png` (1024×1024)·`E26_hmph_walkaway.png` (832×1248) · статус generated

## Сценовые изображения серии (scenes v1.0, 2026-11-16)
Шестая ось — сценические рисунки серии с участием всех членов команды: обложки, кадры комикса, миниатюры карточек. Первая партия — **Первый шаг оптимизации** («ОО, вы любите… производные?»), 6 рисунков: 2 обложки, 3 кадра пролога (Хару, Сия, Моа), 1 миниатюра карточки ahnboat.xyz.
- Страница галереи: [scenes.html](https://adminmrobo.github.io/fruitfly-lab-expressions/scenes.ru.html) (открывается из «Сценические рисунки серии →» на первой странице библиотеки выражений)
- Рисунки: `images/scenes/optimization_first_step/fs_*.webp` · исходные изображения: `images/_sheets/scenes/optimization_first_step/fs_*.png`
- Спецификация: `specs/scenes/README.md` · список: `specs/scenes/scenes.json` · промпты: `specs/scenes/PROMPTS_optimization_first_step.md`
- Реплики в рисунки не вписываются — они добавляются текстом на странице. Пародия заимствует только интонацию; персонажи и наряды другой работы не используются.
- Текущий статус: 6 изображений **одобрены (approved, 2026-11-16)**, используются в optimization_3d_map `first_step_1.html` и `first_step_2.html`.

## Три кадра селфи на фоне телефона (phone v1.5, 2026-11-27)
Трёхкадровый комикс с вертикальным фоном для телефона (9:16) с женскими персонажами **Хару, Сия и Моа** — P1 ура → P2 удивление в профиль → P3 селфи с викторией крупным планом. На каждого персонажа **1 пиксельная версия + 4 векторных** (вариант без экипировки G0, гарнитура G1, маска G2, каска G3), всего 15 изображений.
- Страница галереи: [phone.html](https://adminmrobo.github.io/fruitfly-lab-expressions/phone.ru.html)
- Рисунки: `images/phone/{персонаж}/PH1_selfie3_{pixel|vector}[_G#_снаряжение].png` (кадры по отдельности `PH1_p1~p3_…`)
- Спецификация: `specs/phone/README.md` · значения: `specs/phone/phone.json` · промпты: `specs/phone/PROMPTS.md`
- Верхние 12% оставлены под часы на заблокированном экране, реплики в рисунок не вписываются. Референс берёт только состав кадров, элементы его персонажей не используются. Гарнитура допустима в общем дизайне (круглые наушники), каска — той же жёлтой, что и в векторной защите U01.
- Текущее состояние: 15 изображений **generated** (2026-11-19, 768×1360) + 45 кадров. Пять изображений, где у P3 было 3–4 руки (Хару G0, G1, G2; Моа G2, G3), перегенерированы только P3 2026-11-27 (`specs/phone/PROMPTS_p3_fix.md`, оригиналы в `images/_sheets/phone/p3_regen/`); остаётся один необязательный повтор (Моа G1 — векторный вариант, но в пиксельном стиле). У P3 Хару и Моа с v1.3 — съёмка с таймером на штативе.

## Импорт из галереи — листы выражений, поз и настроек (gallery_import v1.0, 2026-11-27)
Седьмая ось — рисунки, выбранные из галереи членов лаборатории ([ahnboat_lab_gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/)), которых не было в этой библиотеке. 69 выражений (`GX-E###`) · 26 поз (`GX-P###`) · 31 лист настроек (`GX-S###`), всего 126. Данные для 3D (`GX-C###`) будут добавлены в следующей партии.
- Страница галереи: [gallery_import.html](https://adminmrobo.github.io/fruitfly-lab-expressions/gallery_import.ru.html)
- Рисунки: `images/gallery_import/{expressions,poses,sheets}/*.webp` · исходники: `images/_sheets/gallery_import/…`
- Спецификация: `specs/gallery_import/README.md` · список: `specs/gallery_import/gallery_import.json` (с исходным репозиторием, путём, содержимым, датой создания и промптом)
- Дубликаты (одинаковые файлы или размеры, отличающиеся только фоном, одинаковый ID выражения, а также повторы среди импортированных) удалены, оставлен самый крупный оригинал.
- **v1.1 (2026-12-16)** Из [серии «Сначала структура» — 17 · Карта эмоций](https://adminmrobo.github.io/drawing_lab_17/) (26 базовых выражений: радость, удивление, злость, грусть, неприязнь, страх + движения тела) добавлено 152 картинки как выражения (`GX-E070`~`GX-E221`). Это 79 картинок из руководства по выражениям, перерисованных актёрами (расположение), и 73 карточки выражений с крупными лицами. Впервые появились картинки Художника, поэтому в выбор персонажа добавлен «Художник». У каждой записи указаны `lab17` (эмоция·пункт·номер страницы). Картинки созданы GPT Image.

## Тонкое выражение эмоций (subtle v1.0, 2026-12-16)
Собраны 391 картинка, где главное — выражение и эмоция, из первой серии «Сначала структура» до drawing_lab_17 и серии «Персонаж × ИИ». Разделено по эмоциям и силе (слабо·средне·сильно), можно смотреть по актёрам.
- Страница галереи: [subtle.html](https://adminmrobo.github.io/fruitfly-lab-expressions/subtle.ru.html) (7 языков)
- Картинки: `images/subtle/S###.webp` (длинная сторона 1000 px). Полный размер — по карточке в исходном репозитории.
- Спецификация: `specs/subtle/README.md` · Список: `specs/subtle/subtle.json` (эмоция, сила, актёр, описание, исходный репозиторий и серия, промпт).
- По эмоциям: радость 107 · удивление 46 · злость 34 · грусть 45 · неприязнь 13 · страх 15 · тонкие/смешанные 108 · сравнение эмоций 23
- Исключены импорт галереи (GX-E###), копии библиотеки выражений E01~E24, картинки о складках одежды, позах, сценах, стиле и структуре лица. Серия «Персонаж × ИИ» не вошла, так как в ней нет новых картинок, где главное — выражение.

## Листы персонажей (sheets v1.4, 2026-11-30)
Эталонные картинки, где один персонаж собран в одном листе с разными ракурсами, выражениями, деталями, стилями и одеждой. Их прикрепляют при перерисовке персонажа в других объяснениях. **S1 базовый лист** (полное тело 5 ракурсов · лицо 5 ракурсов · 5 выражений · голова · черты лица · кожа · части тела · 5 повседневных сцен — Хару·Сия·Моа·Доктор × векторный·3D·реалистичный косплей), **S2 референс и разворот** (bodyshot 4 · спереди/сбоку/сзади 3 · выражения 4 · позы 2, все шесть), **S3 сравнение стилей по эпохам** (80·90·2000·2010-е, все шесть), **S4 карточка профиля** (оконная гостиная + полное тело + вставка лица), **S5 9 выражений в ч/б комиксе и цветном аниме**, **S6 9 выражений в цветном аниме от красивого к комичному** (S4~S6 — только четыре человека) — всего 36 картинок.
- Страница галереи: [sheets.html](https://adminmrobo.github.io/fruitfly-lab-expressions/sheets.ru.html)
- Картинки: `images/sheets/{персонаж}/SH1_ref_{vector|3d|photo}.webp` · `SH2_turnaround` · `SH3_eras` · `SH4_card` · `SH5_mix9` · `SH6_gag9` (исходные PNG `images/_sheets/sheets/`)
- Спецификация: `specs/sheets/README.md` · Настройки: `specs/sheets/sheets.json` · Промпты: `specs/sheets/PROMPTS.md` · Запросы Genspark: `specs/sheets/requests/R1~R5`
- Все персонажи — взрослые (20-летние), на картинках нет текста и имён (названия разделов добавляются на странице), нет школьной формы и открытых сцен; реалистичный вариант — вымышленная взрослая модель. Справочные листы используются только для расположения и разделения на блоки и не сохраняются в репозитории.
- Текущее состояние: 36 картинок **generated** (2026-11-30). S1 3D-версию Доктора пересоздали во взрослых пропорциях; осталось 2 выборочные перегенерации (АбаБот·дрозофила S3, слабое различие эпох). Вкладка `sheet_vector` в базе `v1.20`. Есть переводы на 6 языков (`sheets.{en,zh,ja,ru,uz,vi}.html`) и граф знаний (`kg/pages/sheets.html.*`).

## Макет заявки на товарный знак (trademark v1.1, 2026-11-30)
Черновики Genspark для трёх заявок — **ассистент Хару** (только фигура), **Сия и Моа** (всегда вместе, одна заявка на дуэт), **символ исследовательского судна AHNBOAT** (буквы `AHNBOAT` соединяет человек) — **12 кандидатов для финальной заявки** (H-1~H-4 · D-1~D-4 · A-1~A-4: цветная базовая версия, ч/б версия, 2-цветная, упрощённая, значок, пиксельная) и **9 первичных черновиков v2** (1-A~1-D · 2-A~2-E). У каждой карточки — миниатюра 48×48 (логотип 32×32), заметки о проверке и промпт.
- Страница галереи: [trademark.html](https://adminmrobo.github.io/fruitfly-lab-expressions/trademark.ru.html)
- Картинки: `images/trademark/{final,v2}/…/*.webp` (+ миниатюры `_48.png`·`_32.png`) · Исходные PNG `images/_sheets/trademark/{final,v2}/`
- Спецификация: `specs/trademark/README.md` · Настройки: `specs/trademark/trademark.json` · Запросы: `specs/trademark/PROMPTS_final.md`·`PROMPTS_v2.md`
- Все изображения — черновики. Выбранный вариант нужно перерисовать вручную в векторе и проверить по KIPRIS; подача в классе 41 на физлицо в порядке Хару → Сия и Моа → AHNBOAT. Вкладка `trademark_drafts` в базе `v1.21`. Переводов пока нет (только корейский оригинал).

## База персонажей (Excel, `db/`)
Файл-база, где собраны персонажи, выражения, движения, причёски и векторные 3D-данные. При каждом изменении векторов **добавляется новый файл** `db/fruitfly_character_db_v{версия}_{дата}.xlsx`, предыдущие версии не удаляются. Что изменилось в каждой версии — `db/README.md`.

## Правила коммитов
Автором и коммитером всех коммитов в этом репозитории указан только adminmrobo (sangsun.ahn@gmail.com). Строки с другими соавторами (Co-Authored-By) в сообщения коммитов не добавляются.

---

<a id="vi"></a>

# Phòng thí nghiệm Ruồi giấm · Thư viện biểu cảm nhân vật

Kho lưu **96 ảnh biểu cảm** của 4 nhân vật trong thế giới truyện «Phòng thí nghiệm Ruồi giấm», cùng **đặc tả biểu cảm (MD)** gắn 1:1 với từng ảnh.

- 4 nhân vật × 24 biểu cảm chung (E01~E24)
- Phong cách: pixel art thời SNES 16-bit
- Mở `index.html` để xem ngay ảnh, đặc tả và prompt sinh ảnh trong thư viện

## Ngôn ngữ

Series này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật

| Chiều cao | Nhân vật | Biệt danh · vai trò | Biểu cảm gốc → hiện tại |
|---|---|---|---|
| `haru` | **Haru** | Nghệ danh **Sena** · trợ lý (tiến hành và ghi chép thí nghiệm) | 6 → 24 |
| `doctor` | **Tiến sĩ** | Professor · giải thích·trọng tài·người dẫn | 2 → 24 |
| `jupanbot` | **AbaBot** | AbaBot · đối thủ B "Tự tin" | 9 → 24 |
| `fruitfly` | **Ruồi giấm** | Nhà nghiên cứu Ruồi giấm · Đối thủ A "nghi ngờ" | 6 → 24 |
| `sia` | **Sia** (No.005) | Thực tập sinh hầu gái · trọng tài·khán giả | Đặc tả 24 · Ảnh 24 |
| `moa` | **Moa** (No.006) | Thực tập sinh hầu gái · khán giả·trọng tài · trang phục công sở | Đặc tả 24 · Ảnh 24 |
| `x1`·`x2`·`x3` | **Chưa công bố** (No.007~009) | Ô bóng dáng · hiển thị khi nhấn nút | Đặc tả 24 mỗi người · Ảnh 9 mỗi người (E13·E01·E03·E02·E04·E09·E16·E15·E24) |

### Thành viên mới (2026-11-11)
- Sia và Moa dùng **cùng 24 biểu cảm và cùng cấu trúc đặc tả** như Haru; động tác có **cùng bố cục** với Tiến sĩ và trợ lý (Sia S1~S15 = vị trí Tiến sĩ bên phải, Moa M1~M16 = vị trí trợ lý bên trái, gồm 3 ảnh trọng tài và 2 ảnh khán giả, Moa công sở M16).
- Bản cơ bản·bản vector (tạo ngày 2026-11-11): vector `refs/original/sia_vector_base.png`·`moa_vector_base.png`, sheet gốc biểu cảm `images/_sheets/expressions/`.
- Bản cơ bản (tạo ngày 2026-11-11): sheet thiết lập `refs/original/sia_sheet.png`·`moa_sheet.png`, 8 hướng `images/_sheets/interns_turnaround8.png`, ảnh nhóm sáu thành viên `images/_sheets/lab6_lineup.png` (bản chuẩn của AbaBot).
- X1~X3 chưa công bố là chỗ dành cho thành viên sẽ tham gia sau này. Phải nhấn **nút 🔒** trong thư viện, trang động tác hoặc danh sách thành viên thì mới thấy.
- Thứ tự và prompt tạo bản cơ bản: [`specs/interns/PROMPTS_base.md`](specs/interns/PROMPTS_base.md) · Động tác: [`specs/motions/PROMPTS_interns.md`](specs/motions/PROMPTS_interns.md) · Quy tắc chưa công bố: [`specs/spares/README.md`](specs/spares/README.md)

> Haru và Sena là cùng một người. Cách gọi mặc định là "Haru"; chỉ gọi "Sena" trong bối cảnh dùng nghệ danh như phát sóng hay biểu diễn. Ngoại hình và bộ biểu cảm giống nhau.

## Cấu trúc thư mục

```
.
├─ index.html                  # 갤러리 (GitHub Pages 진입점)
├─ characters3d.html           # 3D 캐릭터 설정 화면
├─ chars3d/lab3d.js            # 3D 모델 모듈 (+ tools/ 렌더러)
├─ README.md
├─ images/
│  ├─ haru/        E01_joy.png … E24_shock.png
│  ├─ doctor/      …
│  ├─ jupanbot/  …
│  ├─ fruitfly/    …
│  └─ _sheets/     # 생성 원본 시트 (칸별로 자르기 전)
├─ specs/
│  ├─ README.md                # 공통 표정 ID 표, 연결 규칙
│  └─ {캐릭터}/
│     ├─ 00_character_core.md  # 이름·역할, 외형 고정값, 프롬프트 토큰
│     ├─ README.md             # 표정 24종 목록
│     ├─ expressions.json      # 자동화용 (프롬프트·네거티브·대사 포함)
│     └─ expressions/E01_joy.md … E24_shock.md
└─ refs/
   ├─ specs/jupanbot/00_character_core.md   # 세계관·캐릭터 설정서
   └─ original/                 # 원본 캐릭터 시트 7장
```

## Trưng bày chiêu tuyệt kỹ (specials v1.0, 30/11/2026)

6 nhân vật × 3 chiêu = **18 chiêu**. Chọn nhân vật ở đầu thư viện động tác [`motions.html#special`](motions.vi.html#special). Mỗi chiêu có **màn hình chiêu** (một ảnh gồm tư thế chính, quỹ đạo, hiệu ứng va chạm; lệnh được gắn bằng mã) và **màn hình động** (8 khung hình di chuyển theo quỹ đạo với vệt mờ và hiệu ứng va chạm) hiển thị cạnh nhau. Phòng tập tầng 3 Lab Town cũng dùng cùng một bộ máy.

- Ảnh màn hình chiêu: tạo bằng Genspark rồi đặt vào `images/specials/{nhân vật}/{ID}_showcase.webp` (1600×900), trang sẽ tự chuyển đổi hiển thị. Nếu chưa có ảnh, sẽ hiện màn hình tạm được ghép từ khung hình.
- Ảnh màn hình chiêu cho cả 18 chiêu đã đủ (1360×768). Cũng đã tạo lại tờ động tác chiêu của F4~F6 ruồi giấm và R3~R5 AbaBot, cắt thành 48 khung hình (`specials/cut_sheet.py`). Thư viện động tác nay có 65 tờ và 512 khung hình.
- 1.4 (19/12/2026): thêm tờ né tránh D11 (Tiến sĩ) và A11 (Haru), thành 67 tờ và 528 khung hình. Trong thư viện động tác đã tạo mục "Trang sử dụng động tác này" (mục đầu là [markov_player](https://adminmrobo.github.io/markov_player/)).
- Prompt: [`specs/specials/PROMPTS_specials.md`](specs/specials/PROMPTS_specials.md) · Yêu cầu theo cuộc trò chuyện Genspark: [`specs/specials/requests/`](specs/specials/requests/) · Đặc tả: [`specs/specials/README.md`](specs/specials/README.md)

## Thư viện động tác·trang phục (motion v1.1, 2026-11-08)

Ngoài biểu cảm, đã thêm **59 sheet động tác toàn thân (464 khung)** cho sáu nhân vật và thành viên chưa công bố (gồm Sia S1~S15 · Moa M1~M16 · X1A~X3A). Thư viện: [`motions.html`](motions.vi.html) · Đặc tả: [`specs/motions/README.md`](specs/motions/README.md)

| Nhân vật | Sheet | Động tác |
|---|---|---|
| Tiến sĩ | D1~D10 | Đứng·đi bộ, nhảy·lao tới, móc·đỡ·trúng đòn, chiến thắng·KO, 3 chiêu đặc biệt (phân rã giá trị kỳ dị·sóng broadcast·phản đòn lan truyền ngược), 3 trang phục, đồ chiến đấu·lao cyber·chiêu đặc biệt |
| Haru | A1~A10 | Đứng·đi bộ, nhảy·lao tới, móc·đỡ·trúng đòn, chiến thắng·KO, 3 chiêu đặc biệt (liên đòn one-hot·đá gradient descent·phản đòn lan truyền ngược), 3 trang phục, đồ chiến đấu·lao cyber·chiêu đặc biệt |
| Ruồi giấm | F1~F3 | Trọng tài: chờ·ra hiệu bắt đầu, phán quyết trái phải, hòa·nghi ngờ |
| AbaBot | R1~R2 | Bảng điểm: chờ·tính toán bằng bàn tính, reo hò·thất vọng |

```
images/_sheets/motion/{시트}_{who}.png     생성 원본 (Genspark)
images/motions/{캐릭터}/{시트}_fNN.webp    투명 배경 프레임
specs/motions/motions.json                시트·구간·보는 쪽·기준 프레임·프롬프트
specs/motions/PROMPTS.md, PROMPTS_v1.1.md  캐릭터별 생성 프롬프트
```

## Cài đặt nhân vật 3D (lab3d v1.0, 2026-11-12)

Đã dựng **mô hình 3D cùng tỷ lệ** cho tất cả nhân vật (Tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa·Moa công sở·X1~X3 chưa công bố). Mục đích là đưa vào cảnh nhà máy 3D mà không lệch so với chuẩn 2D.
Trang cài đặt: [`characters3d.html`](characters3d.vi.html) · Tài liệu đặc tả: [`specs/3d/README.md`](specs/3d/README.md)

| Hạng mục | Nội dung |
|---|---|
| Mô hình | `chars3d/lab3d.js` — module three.js. Dùng `createLab3D(THREE).build('doctor', {unit: 1.75})` là có thể dùng ngay trong các trang 3D khác |
| Vector ảnh | Mỗi nhân vật có 8 hướng × 2 độ cao (tầm mắt 8° · góc nhìn nhà máy 32°) + 8 tư thế + 3 biểu cảm = 27 ảnh, tổng 270 ảnh (`images/3d/`) |
| Sheet | `images/3d/_sheets/{slug}_3d_sheet.png`, ảnh xếp hàng toàn bộ `lab10_lineup_3d_e08.png`·`_e32.png` |
| Danh mục·giá trị cài đặt | `specs/3d/views.json` (mỗi ảnh một dòng), `specs/3d/characters3d.json` (chiều cao·bảng màu·giá trị cố định 3D) |
| Tạo lại | `python3 chars3d/tools/render_views.py` |
| Turnaround pixel 2D | Prompt ở mục 4 của tài liệu đặc tả + sheet 3D làm ảnh tham chiếu |

## Quy tắc liên kết 1:1

```
specs/{캐릭터}/expressions/{ID}_{slug}.md   ↔   images/{캐릭터}/{ID}_{slug}.png
```

Ví dụ: `specs/jupanbot/expressions/E19_sparkle_eyes.md` ↔ `images/jupanbot/E19_sparkle_eyes.png`

Khối cài đặt ở đầu mỗi tệp MD đặc tả có `image_file`, `image_status` và `original_match`.

## Mã biểu cảm chung

| Nhóm | ID |
|---|---|
| Cảm xúc cơ bản | E01 Vui · E02 Buồn · E03 Giận · E04 Ngạc nhiên · E05 Sợ hãi · E06 Ghê tởm |
| Công việc | E07 Giải thích · E08 Hướng dẫn · E09 Suy nghĩ · E10 Xác nhận · E11 Xin lỗi · E12 Cổ vũ |
| Cảm xúc tinh tế | **E13 Cơ bản (ảnh chuẩn)** · E14 Ngượng ngùng · E15 Bối rối · E16 Tự hào · E17 Buồn ngủ · E18 Hờn dỗi |
| Phóng đại hài hước | E19 Mắt lấp lánh · E20 Mồ hôi lạnh · E21 Khóc như thác · E22 Sừng quỷ · E23 Choáng · E24 Sốc |

## Cấu trúc tệp MD đặc tả

1. 1. Ý đồ cảm xúc · 2. Tình huống dùng · 3. Đối chiếu với bản gốc
4. Chỉ dẫn theo từng bộ phận (mỗi nhân vật khác nhau. VD: AbaBot là điểm ảnh màn hình, Ruồi giấm là mí mắt mắt kép)
5. Hạng mục cố định · 6. Ví dụ lời thoại
7. **Prompt sinh ảnh hoàn chỉnh (EN)**: chỉ cần dán nguyên văn để dùng
8. Negative prompt · 9. Điều cấm · 10. Danh mục kiểm tra

## Khi tạo ảnh mới

1. Sao chép prompt ở mục 7 của đặc tả (`prompt_en` trong `expressions.json` cũng là nội dung này).
2. Đưa kèm sheet gốc của nhân vật trong `refs/original/` và `images/{nhân vật}/E13_neutral.png` làm ảnh tham chiếu.
3. Lưu kết quả vào đường dẫn `image_file` của đặc tả với cùng tên tệp, rồi cập nhật `image_status` thành `approved` hoặc trạng thái tương ứng.

## Nguồn ảnh

| Phân loại | Nội dung |
|---|---|
| Cắt từ ô ảnh gốc | 6 ảnh AbaBot (`jupanbot_ref_genspark_v0.png`) và 9 ảnh Ruồi giấm (`fruitfly_sprites_6.png`). Thư viện đánh dấu là "gốc" |
| Tạo mới | 81 ảnh còn lại. Đưa sheet gốc làm ảnh tham chiếu, tạo sheet 6 ô rồi cắt từng ô (`images/_sheets/`) |

## Đưa lên GitHub

```bash
git init
git add .
git commit -m "Fruit Fly Lab expression library v1.1"
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

**GitHub Pages:** chọn **Settings → Pages → Branch: `main` / root** thì thư viện sẽ mở tại `https://<USER>.github.io/<REPO>/`. Có sẵn `.nojekyll` nên tên thư mục được phục vụ nguyên vẹn.

> Nếu nhấp đúp `index.html` trên máy, trình duyệt có thể chặn đọc JSON vì chính sách bảo mật. Khi đó hãy chạy `python3 -m http.server` rồi mở `http://localhost:8000`.

## Lưu ý

Series này là phim hài giáo dục. Các cách diễn đạt liên quan đến cổ phiếu·bitcoin chỉ là dàn dựng để giải thích kỹ thuật dự đoán, không phải khuyến nghị đầu tư. Không dùng logo doanh nghiệp hay tiền điện tử thật.


## Hướng dẫn phong cách kiểu tóc (hair v1.2, 30/11/2026)
Là trục thứ tư chỉ áp dụng cho các nhân vật nữ **Haru·Sia·Moa** (không tính X1~X3 chưa công bố). 30 phong cách = H00 bản chuẩn + H01~H29 (buộc nửa đầu, đuôi ngựa, tết, xoắn, búi, phụ kiện), mỗi nhân vật có một cặp tranh nhìn trước và sau 3/4.
- Thư viện: `hair.html` · Đặc tả: `specs/hair/README.md` · Thiết lập: `specs/hair/hair.json` · Prompt: `specs/hair/PROMPTS.md` (11 tờ mỗi nhân vật + danh mục 3×3 tùy chọn)
- Khi chưa chọn H thì dùng H00 (chuẩn). Biểu cảm·động tác·3D vẫn theo chuẩn H00.
- Hiện trạng: đã cắt 21 sheet Genspark (`images/_sheets/hair/`) thành 120 ảnh (`images/hair/{nhân vật}/H##_{slug}_front|back.png`, 512×512 trong suốt). Trạng thái generated, sẽ đổi thành approved sau khi kiểm duyệt.
- Bổ sung v1.1: 10 kiểu H20~H29 (wolf cut, tóc ngắn bất đối xứng, tóc xoăn thấp kiểu mesh, twist up, two-side up, low twintails, loose drill twintails, braid hairband, fishtail braid, high ponytail). Đã cắt 12 tấm sheet (`{nhân vật}_hair_8~11`) và phản ánh 60 tấm (generated). Thêm khung xem sheet 3×3 (ảnh trước + vòng tròn dáng sau lưng + dải tên) vào `hair.html`.
- v1.2: đổi tên trang thành 'Hướng dẫn phong cách kiểu tóc', thêm dạng hướng dẫn G1 tờ thiết lập và G2 phác thảo biến hình (mỗi nhân vật 2 tấm) — đã phản ánh 6 tấm.
- Dịch và chỉ mục tri thức: `specs/hair/i18n.json` giúp 6 bản ngoại ngữ hiển thị tên phong cách, nhóm, quy tắc và hướng dẫn bằng ngôn ngữ của mình. Nút chỉ mục tri thức tăng từ 11 lên 19 (hướng dẫn G1·G2, xem tờ 3×3, tóc ngắn, cắt tờ, 1 câu hỏi mở).

## Vector trang phục·động tác nhà máy (factory v1.0, 2026-11-14)
Trục thứ năm dành cho cảnh hiện trường sản xuất. 8 trang phục (U00 chuẩn + U01 đồng phục hiện trường · U02 đồ phòng sạch · U03 bảo hộ công đoạn nhiệt độ cao · U04 đồ bảo trì thiết bị · U05 đồ kiểm tra chất lượng · U06 quản lý sản xuất · U07 đồ vệ sinh thực phẩm) và 16 động tác (P01 hô khẩu hiệu an toàn ~ P16 kiểm tra vệ sinh tay, tư thế then chốt) áp dụng cho sáu thành viên (Tiến sĩ·Haru·Ruồi giấm·AbaBot·Sia·Moa). Không tính X1~X3 chưa công bố.
- Thư viện: `factory.html` · Đặc tả: `specs/factory/README.md` · Giá trị cài đặt: `specs/factory/factory.json` · Prompt: `specs/factory/PROMPTS.md` (3 sheet mỗi nhân vật, tổng 18 sheet)
- Khi chưa chọn U thì dùng U00 (chuẩn). Khi đứng gần máy, buộc tóc dài (kiểu H02·H17) hoặc cho vào mũ.
- Hiện trạng: đã cắt 18 sheet Genspark thành 144 ảnh, **đã duyệt (approved, 2026-11-14)**, script cắt `specs/factory/cut_sheets.py`. Ghi chú kiểm duyệt ở mục 5 của README đặc tả.

## Biểu cảm mở rộng E25 Hihi (2026-11-15)
Biểu cảm mở rộng chỉ dành cho Haru·Sia·Moa. Chung là nháy một mắt + thè đầu lưỡi + nghiêng đầu; cử chỉ tay theo tính cách: Haru dấu V · Sia chạm má · Moa nắm tay "cốc".
- Định nghĩa: `specs/extensions/E25_teehee.md` · Hướng dẫn Genspark: `specs/extensions/PROMPTS_E25_teehee.md`
- Đặc tả: `specs/{haru,sia,moa}/expressions/E25_teehee.md` ↔ ảnh `images/{haru,sia,moa}/E25_teehee.png`
- Biến thể: mỗi nhân vật thêm 2 ảnh shy (e thẹn)·playful (tinh nghịch) → `images/{nhân vật}/E25_teehee_shy.png`·`E25_teehee_playful.png`
- Hiện trạng: đã phản ánh 9 ảnh (3 nhân vật × cơ bản·shy·playful), **đã duyệt (approved, 2026-11-15)**. Xuất hiện trong nhóm 'Cường điệu truyện tranh' của thư viện.

## Biểu cảm mở rộng E26 Hừ (định nghĩa 2026-11-16 · phản ánh 6 ảnh 2026-11-17)
- Định nghĩa: `specs/extensions/E26_hmph.md` · Hướng dẫn Genspark: `specs/extensions/PROMPTS_E26_hmph.md`
- Đối tượng Haru·Sia·Moa, mỗi người 1 ảnh cơ bản + 1 biến thể walkaway (quay đi bước đi, toàn thân chibi). Ảnh tham khảo chỉ được chuyển thành mô tả chữ về yếu tố biểu cảm, không đính kèm.
- Đặc tả: `specs/{haru,sia,moa}/expressions/E26_hmph.md`·`E26_hmph_walkaway.md` ↔ ảnh `images/{nhân vật}/E26_hmph.png`(1024×1024)·`E26_hmph_walkaway.png`(832×1248) · trạng thái generated

## Tranh cảnh series (scenes v1.0, 2026-11-16)
Trục thứ sáu gom tranh cảnh có các thành viên cùng xuất hiện, như ảnh bìa, khung truyện và ảnh thu nhỏ thẻ của series giải thích. Đợt đầu là **Bước đầu tối ưu** ("Hỏi thật… bạn có thích đạo hàm không?") gồm 6 ảnh — 2 ảnh bìa, 3 khung truyện mở đầu (Haru·Sia·Moa), 1 ảnh thu nhỏ thẻ ahnboat.xyz.
- Trang tranh cảnh: [scenes.html](https://adminmrobo.github.io/fruitfly-lab-expressions/scenes.vi.html) (vào từ "Tranh cảnh series →" trên trang đầu Thư viện biểu cảm)
- Tranh: `images/scenes/optimization_first_step/fs_*.webp` · Bản gốc sinh ra: `images/_sheets/scenes/optimization_first_step/fs_*.png`
- Đặc tả: `specs/scenes/README.md` · Danh mục: `specs/scenes/scenes.json` · Prompt: `specs/scenes/PROMPTS_optimization_first_step.md`
- Bong bóng thoại để trống trong tranh, lời thoại được thêm bằng chữ trên trang. Parody chỉ mượn giọng điệu, không dùng nhân vật hay trang phục của tác phẩm khác.
- Hiện trạng: 6 ảnh **đã duyệt (approved, 2026-11-16)**, nơi sử dụng optimization_3d_map `first_step_1.html`·`first_step_2.html`.

## Ảnh selfie nền điện thoại 3 khung (phone v1.5, 2026-11-27)
Đây là bộ truyện tranh 3 khung với nền điện thoại dọc (9:16) về các nhân vật nữ **Haru, Sia và Moa** — P1 giơ tay hoan hô → P2 nghiêng mặt giật mình → P3 selfie cận cảnh làm dấu chữ V. Mỗi nhân vật có **1 bản pixel + 4 bản vector** (không trang bị G0, tai nghe G1, khẩu trang G2, mũ bảo hộ G3), tổng cộng 15 ảnh.
- Trang tranh: [phone.html](https://adminmrobo.github.io/fruitfly-lab-expressions/phone.vi.html)
- Tranh: `images/phone/{nhân vật}/PH1_selfie3_{pixel|vector}[_G#_trang bị].png` (từng khung cắt riêng `PH1_p1~p3_…`)
- Đặc tả: `specs/phone/README.md` · Giá trị cài đặt: `specs/phone/phone.json` · Prompt: `specs/phone/PROMPTS.md`
- 12% trên cùng để trống cho vị trí đồng hồ màn hình khóa, lời thoại không đưa vào tranh. Ảnh tham khảo chỉ mượn bố cục khung, không dùng yếu tố nhân vật của tác phẩm đó. Tai nghe kiểu thông thường (chụp tai tròn) được phép; mũ bảo hộ phải cùng màu vàng với mũ bảo hộ vector nhà máy U01.
- Trạng thái hiện tại: 15 ảnh **generated** (2026-11-19, 768×1360) + 45 khung truyện. 5 ảnh có P3 bị 3~4 cánh tay (Haru G0·G1·G2, Moa G2·G3) đã được sửa bằng cách tạo lại riêng P3 vào 2026-11-27 (`specs/phone/PROMPTS_p3_fix.md`, bản gốc `images/_sheets/phone/p3_regen/`); còn 1 ảnh tùy chọn cần tạo lại (Moa G1, là bản vector nhưng lại mang phong cách pixel) — P3 của Haru·Moa từ v1.3 chụp bằng hẹn giờ trên chân máy ba chân

## Nhập thư viện — biểu cảm·tư thế·sheet thiết lập (gallery_import v1.0, 2026-11-27)
Thư viện thứ bảy gồm các ảnh chọn từ thư viện thành viên phòng thí nghiệm ([ahnboat_lab_gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/)) mà chưa có trong thư viện này. 69 biểu cảm (`GX-E###`) · 26 tư thế (`GX-P###`) · 31 sheet thiết lập (`GX-S###`), tổng 126 ảnh. Dữ liệu tọa độ 3D (`GX-C###`) sẽ thêm ở đợt sau.
- Trang thư viện: [gallery_import.html](https://adminmrobo.github.io/fruitfly-lab-expressions/gallery_import.vi.html)
- Tranh: `images/gallery_import/{expressions,poses,sheets}/*.webp` · Bản gốc: `images/_sheets/gallery_import/…`
- Đặc tả: `specs/gallery_import/README.md` · Danh mục: `specs/gallery_import/gallery_import.json` (gồm kho gốc·đường dẫn·nội dung·ngày tạo·prompt)
- Đã loại các ảnh trùng với ảnh có sẵn (cùng tệp hoặc kích thước, hoặc chỉ khác nền, hoặc cùng mã biểu cảm) và trùng giữa các ảnh được nhập; chỉ giữ bản gốc lớn nhất.
- **v1.1 (16/12/2026)** Đã thêm 152 tranh biểu cảm cơ bản 26 (vui·ngạc nhiên·giận·buồn·ghét·sợ + động tác cơ thể) từ [Vẽ cấu trúc trước · Phòng thí nghiệm 17 · bài Bản đồ cảm xúc](https://adminmrobo.github.io/drawing_lab_17/) thành biểu cảm (`GX-E070`~`GX-E221`). Gồm 79 tranh bố cục vẽ lại bằng diễn viên từ phía sách hướng dẫn biểu cảm, và 73 thẻ biểu cảm lấy khuôn mặt lớn nhất; đây là lần đầu tranh của Sakka sensei được đưa vào, nên đã thêm 'Sakka sensei' vào bộ lọc nhân vật. Mỗi mục có `lab17` (nhóm cảm xúc·mục·số trang tham chiếu). Tranh được tạo bằng GPT Image.

## Biểu cảm tinh tế (subtle v1.0, 16/12/2026)
Thu thập 391 tranh có biểu cảm·cảm xúc là chủ đề chính, từ tập đầu của Vẽ cấu trúc trước đến drawing_lab_17, và loạt Nhân vật × AI. Phân theo nhóm cảm xúc và mức (nhẹ·vừa·mạnh) và có thể xem theo từng diễn viên.
- Trang thư viện: [subtle.html](https://adminmrobo.github.io/fruitfly-lab-expressions/subtle.vi.html) (7 ngôn ngữ)
- Tranh: `images/subtle/S###.webp` (cạnh dài 1000px). Kích thước gốc được liên kết từ thẻ đến kho lưu trữ gốc.
- Đặc tả: `specs/subtle/README.md` · Danh sách: `specs/subtle/subtle.json` (nhóm·mức·diễn viên·mô tả tranh·kho và tập gốc·prompt)
- Theo nhóm: vui 107 · ngạc nhiên 46 · giận 34 · buồn 45 · ghét 13 · sợ 15 · tinh tế·phức hợp 108 · so sánh nhiều cảm xúc 23
- Đã loại: Nhập thư viện (GX-E###), bản sao Thư viện biểu cảm E01~E24, tranh về nếp áo·tư thế·bối cảnh·phong cách·cấu trúc khuôn mặt. Loạt Nhân vật × AI không có tranh mới có biểu cảm là chủ đề chính nên không được đưa vào lần này.

## Tờ thiết lập nhân vật (sheets v1.4, 30/11/2026)
Tranh chuẩn tập hợp một thành viên trong nhiều góc·biểu cảm·bộ phận·phong cách·trang phục trên một tấm. Khi vẽ lại nhân vật với giống hệt ở các giải thích khác, đính kèm tranh này. **S1 tờ thiết lập cơ bản** (toàn thân 5 góc·mặt 5 góc·biểu cảm 5·đầu·nét mặt·da·bộ phận cơ thể·cảnh sinh hoạt 5 — Haru·Sia·Moa·Tiến sĩ × bản vector·3D·cosplay thực tế), **S2 tham chiếu·turnaround** (body shot 4·trước bên sau 3·biểu cảm 4·tư thế 2, sáu thành viên), **S3 chia 4 theo phong cách từng thập niên** (80·90·2000·2010, sáu thành viên), **S4 thẻ hồ sơ trang phục đi ra ngoài** (phòng khách cạnh cửa sổ + toàn thân + mặt chèn), **S5 biểu cảm 9 khung truyện đen trắng·anime màu**, **S6 9 khung biểu cảm mặt đẹp·mặt gag anime màu** (S4~S6 chỉ 4 thành viên dạng người) — tổng 36 tấm.
- Trang thư viện: [sheets.html](https://adminmrobo.github.io/fruitfly-lab-expressions/sheets.vi.html)
- Tranh: `images/sheets/{nhân vật}/SH1_ref_{vector|3d|photo}.webp` · `SH2_turnaround` · `SH3_eras` · `SH4_card` · `SH5_mix9` · `SH6_gag9` (PNG gốc `images/_sheets/sheets/`)
- Đặc tả: `specs/sheets/README.md` · Thiết lập: `specs/sheets/sheets.json` · Prompt: `specs/sheets/PROMPTS.md` · Yêu cầu Genspark: `specs/sheets/requests/R1~R5`
- Tất cả thành viên đều là người trưởng thành 20 tuổi, không có chữ hay tên trong tranh (tên khung được thêm ở trang), không có vẻ đồng phục học sinh·hở hang, bản thực tế là người mẫu trưởng thành hư cấu. Ảnh tham chiếu bố cục chỉ được mượn và không đưa vào kho lưu trữ.
- Trạng thái hiện tại: 36 tấm **generated** (30/11/2026). Đã tạo lại tranh 3D S1 của Tiến sĩ theo tỉ lệ người trưởng thành và thay thế; còn 2 tấm tạo lại tùy chọn (AbaBot·Ruồi giấm S3, khác biệt theo thập niên còn yếu). Tab `sheet_vector` của DB `v1.20`. Đã có 6 bản ngoại ngữ (`sheets.{en,zh,ja,ru,uz,vi}.html`) và chỉ mục tri thức (`kg/pages/sheets.html.*`).

## Bản nháp đăng ký nhãn hiệu (trademark v1.1, 30/11/2026)
Bản nháp Genspark cho ba mục đăng ký — **Trợ lý Haru** (chỉ hình), **Sia·Moa** (luôn là bộ đôi, 1 mục đôi), và **biểu tượng tàu nghiên cứu AHNBOAT** (chữ `AHNBOAT` do người ghép thêm). Gồm **12 ảnh ứng viên đăng ký cuối** (H-1~H-4 · D-1~D-4 · A-1~A-4: bản chính màu·bản chính đen trắng·bản 2 màu/đơn giản hóa/huy hiệu·pixel) và **9 ảnh bản nháp đầu v2** (1-A~1-D · 2-A~2-E) ở bước trước. Mỗi thẻ có bản thu nhỏ 48×48 (logo 32×32), ghi chú kiểm tra và prompt.
- Trang thư viện: [trademark.html](https://adminmrobo.github.io/fruitfly-lab-expressions/trademark.vi.html)
- Ảnh: `images/trademark/{final,v2}/…/*.webp` (+ bản thu nhỏ `_48.png`·`_32.png`) · PNG gốc `images/_sheets/trademark/{final,v2}/`
- Đặc tả: `specs/trademark/README.md` · Thiết lập: `specs/trademark/trademark.json` · Yêu cầu: `specs/trademark/PROMPTS_final.md`·`PROMPTS_v2.md`
- Tất cả các ảnh đều là bản nháp. Phương án được chọn sẽ được người vẽ lại dạng vector và tra cứu KIPRIS, rồi nộp theo thứ tự Haru → Sia·Moa → AHNBOAT ở nhóm 41 với danh nghĩa cá nhân. Tab `trademark_drafts` của DB `v1.21`. Chưa có bản ngoại ngữ (chỉ có bản gốc tiếng Hàn).

## Cơ sở dữ liệu nhân vật (Excel, `db/`)
Cơ sở dữ liệu gom nhân vật·biểu cảm·động tác·kiểu tóc·vector 3D vào một tệp. Mỗi khi vector thay đổi, **thêm một tệp mới** `db/fruitfly_character_db_v{phiên bản}_{ngày}.xlsx` và không xóa phiên bản trước. Nội dung thay đổi theo phiên bản được ghi trong `db/README.md`.

## Quy tắc commit
Tác giả và người commit của kho lưu trữ này chỉ dùng một tài khoản là adminmrobo (sangsun.ahn@gmail.com). Không thêm dòng đồng tác giả (Co-Authored-By) nào khác vào thông điệp commit.
