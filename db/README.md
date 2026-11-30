# 캐릭터 DB (엑셀) — 판별 보관

캐릭터 벡터(표정·동작·헤어·3D 등)가 바뀔 때마다 새 판을 **추가**합니다. 이전 판은 지우거나 덮어쓰지 않습니다.

- 파일 이름: `fruitfly_character_db_v{판}_{YYYY-MM-DD}.xlsx`
- 가장 최신 판: 아래 표의 맨 아래 줄
- 원본 원칙: 메타데이터·상태·사용 이력은 엑셀이 원본, 그림 파일과 변경 이력은 이 저장소가 원본 (시트 → 저장소 한 방향)

| 판 | 날짜 | 파일 | 바뀐 내용 |
|---|---|---|---|
| v1.0 | 2026-11-11 | [fruitfly_character_db_v1.0_2026-11-11.xlsx](fruitfly_character_db_v1.0_2026-11-11.xlsx) | 첫판: characters · expressions(216) · motion_sheets(59) · motion_segments(127) · usage · 코드표 |
| v1.1 | 2026-11-12 | [fruitfly_character_db_v1.1_2026-11-12.xlsx](fruitfly_character_db_v1.1_2026-11-12.xlsx) | 헤어 어레인지 벡터 추가: hair_styles(20) · hair_vector(60, 하루·시아·모아) · hair_sheets(21) / 3D 다각도 views_3d(270) 추가 / characters에 헤어·3D 집계 열 / 코드표에 헤어 ID / 안내 탭에 버전 기록 |
| v1.2 | 2026-11-12 | [fruitfly_character_db_v1.2_2026-11-12.xlsx](fruitfly_character_db_v1.2_2026-11-12.xlsx) | 헤어 그림 120장 반영 — hair_vector 60행의 image_status를 generated로 |
| v1.3 | 2026-11-14 | [fruitfly_character_db_v1.3_2026-11-14.xlsx](fruitfly_character_db_v1.3_2026-11-14.xlsx) | 공장(제조업 특화) 복장·동작 벡터 추가: factory_wear(8) · factory_poses(16) · factory_vector(144, 여섯 식구, planned) · factory_sheets(18) |
| v1.4 | 2026-11-14 | [fruitfly_character_db_v1.4_2026-11-14.xlsx](fruitfly_character_db_v1.4_2026-11-14.xlsx) | 공장 벡터 그림 144장 반영 — factory_vector 144행의 image_status를 generated로 |
| v1.5 | 2026-11-14 | [fruitfly_character_db_v1.5_2026-11-14.xlsx](fruitfly_character_db_v1.5_2026-11-14.xlsx) | 공장 벡터 144장 승인(approved) · 사용 이력: 배터리 AI 공장 시리즈 5개 페이지(①②③④·랩실)의 3D 공장 캐릭터 |
| v1.6 | 2026-11-15 | [fruitfly_character_db_v1.6_2026-11-15.xlsx](fruitfly_character_db_v1.6_2026-11-15.xlsx) | 확장 표정 E25 데헷(teehee) 추가 — expressions에 하루·시아·모아 3행(pending), 안내 탭 버전 기록 |
| v1.7 | 2026-11-15 | [fruitfly_character_db_v1.7_2026-11-15.xlsx](fruitfly_character_db_v1.7_2026-11-15.xlsx) | E25 데헷 그림 9장 반영 — 기본 3행 generated, 변형 shy·playful 6행 추가 |
| v1.8 | 2026-11-15 | [fruitfly_character_db_v1.8_2026-11-15.xlsx](fruitfly_character_db_v1.8_2026-11-15.xlsx) | E25 데헷 9장(하루·시아·모아 × 기본·shy·playful) 승인(approved) |
| v1.9 | 2026-11-16 | [fruitfly_character_db_v1.9_2026-11-16.xlsx](fruitfly_character_db_v1.9_2026-11-16.xlsx) | 시리즈 장면 그림 scene_art 추가 — 최적화 첫걸음 6장(표지 2·프롤로그 3·카드 썸네일 1, approved) · 사용 이력: optimization_3d_map first_step ①② 와 ahnboat.xyz 카드 |
| v1.10 | 2026-11-17 | [fruitfly_character_db_v1.10_2026-11-17.xlsx](fruitfly_character_db_v1.10_2026-11-17.xlsx) | 확장 표정 E26 흥(hmph) 추가 — 하루·시아·모아 × 기본·돌아서 걷기 6행 (generated) |
| v1.11 | 2026-11-19 | [fruitfly_character_db_v1.11_2026-11-19.xlsx](fruitfly_character_db_v1.11_2026-11-19.xlsx) | 폰 배경 셀카 3컷 벡터 추가 — phone_vector 6행(하루·시아·모아 × 픽셀판·벡터판, planned) |
| v1.12 | 2026-11-19 | [fruitfly_character_db_v1.12_2026-11-19.xlsx](fruitfly_character_db_v1.12_2026-11-19.xlsx) | 폰 배경 셀카에 장비 옵션 추가 — phone_vector에 장비 열, 벡터판 G1 헤드셋·G2 마스크·G3 안전모 9행(총 15행, planned) |
| v1.13 | 2026-11-19 | [fruitfly_character_db_v1.13_2026-11-19.xlsx](fruitfly_character_db_v1.13_2026-11-19.xlsx) | 폰 배경 셀카 그림 15장 반영(generated) + 컷 45장, phone_vector 메모 열 — 3장 재생성 권장(P3 손 3개) |
| v1.14 | 2026-11-19 | [fruitfly_character_db_v1.14_2026-11-19.xlsx](fruitfly_character_db_v1.14_2026-11-19.xlsx) | 폰 배경 셀카 재검수 — 재생성 권장 7장(P3 팔 3~4개), 하루·모아 P3를 삼각대 타이머 촬영으로 변경 |
| v1.15 | 2026-11-19 | [fruitfly_character_db_v1.15_2026-11-19.xlsx](fruitfly_character_db_v1.15_2026-11-19.xlsx) | 폰 배경 셀카 2차 반영 — 4장 교체, 남은 재생성 4장 + 선택 1장 |
| v1.16 | 2026-11-30 | [fruitfly_character_db_v1.16_2026-11-30.xlsx](fruitfly_character_db_v1.16_2026-11-30.xlsx) | 캐릭터 설정 시트 벡터 추가: sheet_vector(28행, planned) — S1 기본 설정 시트(하루·시아·모아·박사 × 벡터·3D·실사 코스프레) 12 · S2 레퍼런스·턴어라운드 6 · S3 연대별 화풍 4분할 6 · S4 외출복 프로필 카드 4 |
| v1.17 | 2026-11-30 | [fruitfly_character_db_v1.17_2026-11-30.xlsx](fruitfly_character_db_v1.17_2026-11-30.xlsx) | sheet_vector에 S5 흑백 만화·컬러 애니 표정 9분할 4행 · S6 컬러 애니 고운·개그 표정 9분할 4행 추가(총 36행, planned) |
| v1.18 | 2026-11-30 | [fruitfly_character_db_v1.18_2026-11-30.xlsx](fruitfly_character_db_v1.18_2026-11-30.xlsx) | 설정 시트 그림 36장 반영(generated) — sheet_vector 메모 열에 재생성 권장 1(박사 S1 3D판) · 선택 2(주판봇·초파리 S3) |
| v1.19 | 2026-11-30 | [fruitfly_character_db_v1.19_2026-11-30.xlsx](fruitfly_character_db_v1.19_2026-11-30.xlsx) | 헤어스타일 설정 스타일 가이드 — H20~H29 10종 추가: hair_styles 30행, hair_vector 90행(새 30행 generated, 그림 60장), hair_sheets 42행(8~11장·3×3 카탈로그·가이드 G1·G2) |
| v1.20 | 2026-11-30 | [fruitfly_character_db_v1.20_2026-11-30.xlsx](fruitfly_character_db_v1.20_2026-11-30.xlsx) | 설정 시트 박사 S1 3D판을 성인 비율로 재생성해 교체 (sheet_vector 메모), 남은 재생성 선택 2(주판봇·초파리 S3) |
| v1.21 | 2026-11-30 | [fruitfly_character_db_v1.21_2026-11-30.xlsx](fruitfly_character_db_v1.21_2026-11-30.xlsx) | 상표 출원 시안 trademark_drafts 추가 — 최종 출원 후보 12행(하루 H-1~4 · 시아모아 D-1~4 · AHNBOAT A-1~4) + 1차 시안 v2 9행, generated, 검수 메모 열 |
