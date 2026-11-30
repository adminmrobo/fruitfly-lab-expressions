# 필살기 쇼케이스 명세 (specials v1.0, 2026-11-30)

캐릭터 6명 × 필살기 3개 = 18개. 보는 곳: [`motions.html#special`](../../motions.html#special) · 랩타운 3층 추가수련실(ahn_boat_lab_town `training.html`).

## 파일
```
specials/build_specials.py        데이터 원본(이름 7개 언어·커맨드·궤적·효과·프롬프트) → 아래 파일을 만든다
specials/specials-data.js         엔진이 읽는 데이터 (손으로 고치지 말 것)
specials/specials.js              엔진: SPX.mount(요소, {base, lang, who, chips})
specials/cut_sheet.py             4×2 시트 → 투명 배경 프레임 8장 (구역 기준 위치 보존, frame_size·ground_y 출력)
specials/inject_motions.py        motions*.html 7개 언어판에 쇼케이스·planned 시트를 넣는다
specs/specials/specials.json      같은 데이터, 사람이 보는 명세
specs/specials/PROMPTS_specials.md  Genspark 프롬프트 전체
specs/specials/requests/NN_{who}.md Genspark 대화 하나 = 파일 하나 (캐릭터당 1개)
images/specials/{who}/{ID}_showcase.webp  필살기 화면 그림 (1600×900, 넣으면 자동 반영)
```
고친 뒤에는 `python3 specials/build_specials.py && python3 specials/inject_motions.py`.

## 두 화면
| 화면 | 그리는 법 |
|---|---|
| 필살기 화면 | `{ID}_showcase.webp`가 있으면 그 그림. 없으면 `keys` 프레임을 궤적 위에 늘어놓고 궤적 띠·충격 별·샌드백을 코드로 합성한 임시 화면 |
| 동적 화면 | 프레임 8장(115ms씩, 느리게 300ms)을 `path` 궤적으로 움직이고 `hit` 프레임에 충격 효과. 잔상 켜기/끄기, 멈춤, 처음부터 |

커맨드(화살표·버튼)는 그림에 넣지 않고 두 화면 위 빈 모서리에 HTML로 얹는다. 오른쪽을 보면 왼쪽 위, 왼쪽을 보면 오른쪽 위.

## 필드
- `cmd`: `d df f b db u`, `b*` = 뒤로 모으기. 앞·뒤는 보는 쪽 기준이라 화면에서 화살표가 자동으로 뒤집힌다. `rep: true`는 연타.
- `btn`: `LP 약손 · HP 강손 · LK 약발 · HK 강발`
- `path`: `step rush arc counter barrage spin projectile rise_dive`
- `fx`: `flame slash wave tray cups beads beams bolt clones dust gold`
- `hit`: 충격 효과가 나오는 프레임(1부터). `keys`: 필살기 화면(합성)에 쓰는 프레임.
- `stand_in`: 새 시트가 아직 없을 때 대신 재생할 기존 시트. F4~F6 · R3~R5는 2026-11-30에 들어와 지금은 쓰지 않는다.

## 원본 참고 그림에 대해
기획에 쓴 참고 그림(커맨드 + 시간 순서 자세 + 궤적 + 충격 효과로 된 한 장짜리 필살기 그림)은 다른 작가의 팬아트라서 저장소에 넣지 않았고 Genspark에도 첨부하지 않는다. **구성만** 글로 옮겼다.

## 판 기록
- 2026-11-30 v1.0: 필살기 18개, 필살기 화면 그림 18장(Genspark, 1360×768 그대로 사용), 초파리 F4~F6·주판봇 R3~R5 시트 6장·프레임 48장.
- 알려진 점: 초파리 F4 시트에서 초파리가 컵을 들고 있음(기준 표정 그림을 따라 함). 주판봇 R4·R5는 왼쪽보다 정면에 가깝게 그려짐 — 동적 화면에서는 궤적이 왼쪽으로 움직여 크게 어색하지 않다. 다시 그릴 때는 `IMPORTANT: faces LEFT`를 더 앞에 둔다.
