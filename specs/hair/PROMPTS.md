# 헤어스타일 설정 스타일 가이드 · 생성 프롬프트 (Genspark)

v1.1 (2026-11-29) · 캐릭터마다 시트 11장 — 1~7장은 H00~H19, 8~11장은 v1.1에 더한 H20~H29. 위 줄 = 3/4 앞, 아래 줄 = 같은 머리의 3/4 뒤.
참고 이미지로 `refs/original/{캐릭터}_sheet.png`와 `images/{캐릭터}/E13_neutral.png`를 함께 넣습니다.
받은 시트는 `images/_sheets/hair/{시트}.png`로 저장하고, 앞·뒤 그림을 하나씩 잘라 `images/hair/{캐릭터}/H##_{slug}_front.png`·`_back.png`로 둡니다(512×512 투명).

공통 금지어(negative)는 각 시트 아래에 있습니다. 그림 안에 글자가 들어가면 다시 뽑습니다.

## 하루 (`haru`)

유지할 것: 분홍 + 남색 줄 투톤(앞머리 가운데 굵은 남색 줄, 뒷머리 가운데 남색 줄), 작은 바보털, 파란 눈, 라벤더 후드 + 흰 랩코트

- 번 2개는 하루의 시그니처라 다른 H에서도 **남겨도 된다**(2026-11-12 확정) — 하프 업·포니테일·땋기·액세서리에서 번이 함께 보여도 정상. 업스타일(H14~H19)은 그 머리 모양을 따른다.
- 묶거나 땋은 머리에서도 **남색 줄이 꼬리·땋은 가닥 안으로 이어져** 보여야 한다.
- 바보털은 모든 H에서 유지한다.
- 머리끈·리본은 남색 또는 라벤더.

### `haru_hair_1` — H00 정본 (기본 머리) · H01 하프 업 컬 · H02 로우 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) long straight pink hair to the waist with two round messy hair buns on top of the head; (2) half-up style: the top section gathered at the back of the head, the rest left down in soft loose curls; (3) low ponytail tied at the nape, a few loose face-framing strands, using navy and lavender hair ties or ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_2` — H03 포니 × 웨이브 · H04 사이드 포니테일 · H05 하이 트윈 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) mid-height ponytail with big soft waves in the tail, using navy and lavender hair ties or ribbons; (2) single side ponytail tied above one ear, tail falling over the shoulder, using navy and lavender hair ties or ribbons; (3) high twin ponytails on both sides of the head, long tails, using navy and lavender hair ties or ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_3` — H06 루즈 사이드 트위스트 · H07 사이드 로프 브레이드 · H08 트윈 브레이드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) loose two-strand twist gathered to one side and falling over the shoulder; (2) one thick braid starting near the ear and falling over the shoulder to the chest; (3) two low braids, one on each side, falling in front of the shoulders, using navy and lavender hair ties or ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_4` — H09 하프 업 브레이드 · H10 미디엄 웨이브 · H11 루즈 & 플로잉

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) thin braids running along both sides of the head like a crown and joined at the back, the rest left down; (2) hair worn down with soft medium waves all the way to the ends; (3) all hair let down, long and flowing, no ties, using navy and lavender hair ties or ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_5` — H12 탑 액세서리 · H13 리본 하프 업 · H14 프렌치 트위스트

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) hair worn down with a lavender headband with a small navy bow on top; (2) half-up style tied at the back with a long ribbon whose ends hang down, using navy and lavender hair ties or ribbons; (3) elegant vertical French twist updo at the back of the head, neat and smooth. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_6` — H15 쿠루린파 업 · H16 사이드 시뇽 · H17 풀 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) low loose updo made by flipping and tucking the hair inward at the nape; (2) low chignon bun placed at one side of the nape; (3) one round bun high on the back of the head (a single bun instead of her usual two), navy streak wrapping into the bun. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_7` — H18 탑 노트 · H19 브레이디드 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) messy high top knot on the crown with loose spiky ends; (2) braid wrapped around the head into a bun at the back, crown-braid look. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_8` — H20 울프컷 · H21 비대칭 단발 · H22 로우 메시 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) shoulder-length layered wolf cut, choppy feathered layers framing the face, wispy ends at the nape, keeping her two small round buns on top and the ahoge, the navy streak running down the center of the layered bangs; (2) chin-length asymmetric bob, one side slightly longer, keeping her two small round buns on top and the ahoge, the navy streak down the center of the bangs and the center of the back; (3) loose messy bun low at the nape tied with a lavender scrunchie (her two top buns let down for this style), the navy streak twisting into the low bun, soft strands falling around the face, ahoge kept. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_9` — H23 트위스트 업 · H24 투사이드 업 · H25 로우 트윈테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) hair swept back off the face, thick rope-twisted sections wrapped around the head like a crown and pinned into a neat twist at the back, no braids, the navy streak running through the twists, ahoge kept; (2) her two top buns replaced by two small high side tails made from the top section, the rest left down long, the navy streak visible in the left tail, navy and lavender hair ties, ahoge kept; (3) two low twin tails tied just below the ears, tails resting on the chest, the navy streak continuing into the left tail, ahoge kept, her two top buns kept, using navy and lavender hair ties or ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_10` — H26 루즈 드릴 트윈테일 · H27 브레이드 헤어밴드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) twin tails tied at mid-height, each tail falling in big loose spiral curls, the navy streak spiraling through the left curl, ahoge kept, using navy and lavender hair ties or ribbons; (2) a thin French braid running across the head from ear to ear like a headband just behind her bangs, her two small buns and the ahoge kept above it, the rest left down long, the navy streak woven into the braid. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

### `haru_hair_11` — H28 피시테일 브레이드 · H29 하이 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) one loose fishtail braid with a fine herringbone weave, draped over one shoulder, the navy streak woven through the braid, ahoge kept, using navy and lavender hair ties or ribbons; (2) one high ponytail tied at the crown just behind her two small round buns, the navy streak running down the middle of the tail, ahoge kept, using navy and lavender hair ties or ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color
```

## 시아 (`sia`)

유지할 것: 흑발, 옆으로 넘긴 앞머리 + 얼굴 옆 가는 두 가닥, 회색 눈, 은 귀걸이, 검정 메이드 원피스 + 회색 큰 리본

- 모아와 구별: **흰 프릴·메이드 머리띠는 어떤 H에서도 금지**.
- 장식이 필요한 H(H05·H12·H13)는 회색·숯색만 — H12는 머리띠 대신 **작은 회색 집게핀**.
- 업스타일(H14~H19)에서는 은 귀걸이가 보이게.
- 앞머리 가르마 방향은 모든 그림에서 같은 쪽.

### `sia_hair_1` — H00 정본 (기본 머리) · H01 하프 업 컬 · H02 로우 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) long straight jet-black hair reaching the waist, no headdress; (2) half-up style: the top section gathered at the back of the head, the rest left down in soft loose curls; (3) low ponytail tied at the nape, a few loose face-framing strands, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_2` — H03 포니 × 웨이브 · H04 사이드 포니테일 · H05 하이 트윈 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) mid-height ponytail with big soft waves in the tail, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband; (2) single side ponytail tied above one ear, tail falling over the shoulder, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband; (3) high twin ponytails on both sides of the head, long tails, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_3` — H06 루즈 사이드 트위스트 · H07 사이드 로프 브레이드 · H08 트윈 브레이드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) loose two-strand twist gathered to one side and falling over the shoulder; (2) one thick braid starting near the ear and falling over the shoulder to the chest; (3) two low braids, one on each side, falling in front of the shoulders, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_4` — H09 하프 업 브레이드 · H10 미디엄 웨이브 · H11 루즈 & 플로잉

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) thin braids running along both sides of the head like a crown and joined at the back, the rest left down; (2) hair worn down with subtle soft waves (still clearly jet-black and long); (3) all hair let down, long and flowing, no ties, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_5` — H12 탑 액세서리 · H13 리본 하프 업 · H14 프렌치 트위스트

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) hair worn down with one small soft-gray hair clip on the side of the crown (no headband); (2) half-up style tied at the back with a long ribbon whose ends hang down, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband; (3) elegant vertical French twist updo at the back of the head, neat and smooth. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_6` — H15 쿠루린파 업 · H16 사이드 시뇽 · H17 풀 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) low loose updo made by flipping and tucking the hair inward at the nape; (2) low chignon bun placed at one side of the nape; (3) all hair gathered into one round bun high on the back of the head. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_7` — H18 탑 노트 · H19 브레이디드 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) messy high top knot on the crown with loose spiky ends; (2) braid wrapped around the head into a bun at the back, crown-braid look. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_8` — H20 울프컷 · H21 비대칭 단발 · H22 로우 메시 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) shoulder-length layered wolf cut in jet-black hair, choppy feathered layers, side-swept bangs parted on the same side as her canon hair, the two thin face-framing strands kept, silver earrings visible; (2) chin-length asymmetric bob in jet-black hair, the longer side on the same side her bangs sweep to, silver earrings clearly visible, no headdress; (3) loose messy bun low at the nape tied with a soft gray scrunchie, soft strands falling around the face, silver earrings visible, never white frills. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_9` — H23 트위스트 업 · H24 투사이드 업 · H25 로우 트윈테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) hair swept back off the face, thick rope-twisted sections wrapped around the head like a crown and pinned into a neat twist at the back, no braids, silver earrings visible; (2) two small high side tails made from the top section only with plain charcoal hair ties, the rest left down long, never white frills, never a maid headband; (3) two low twin tails tied just below the ears, tails resting on the chest, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_10` — H26 루즈 드릴 트윈테일 · H27 브레이드 헤어밴드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) twin tails tied at mid-height, each tail falling in big loose spiral curls, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband; (2) a thin French braid running across the head from ear to ear like a headband, jet-black hair, the rest left down long, the braid itself is the only hair accessory — never white frills, never a maid headband. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

### `sia_hair_11` — H28 피시테일 브레이드 · H29 하이 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) one loose fishtail braid with a fine herringbone weave, draped over one shoulder, bangs parted on the same side as canon, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband; (2) one high ponytail tied at the crown, the long jet-black tail swinging down the back, side-swept bangs and the two thin face-framing strands kept, silver earrings visible, using plain charcoal or soft gray hair ties. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills
```

## 모아 (`moa`)

유지할 것: 애쉬 베이지 머리, 가지런한 앞머리, 흰 프릴 머리띠 + 왼쪽 흰 리본, 호박 눈, 카디건 + 체크 리본 타이

- **흰 프릴 머리띠는 모든 H에서 유지**(메이드 차림일 때). 정장(M16) 차림일 때만 없음.
- H02 로우 포니테일은 정장 머리와 같게 **분홍 곱창**으로 묶는다.
- 머리끈·리본은 분홍 또는 흰색.
- 기본 명세의 '포니테일 금지'는 H를 지정하지 않은 그림에만 적용한다.

### `moa_hair_1` — H00 정본 (기본 머리) · H01 하프 업 컬 · H02 로우 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) long ash-beige hair reaching the waist with soft wavy ends; (2) half-up style: the top section gathered at the back of the head, the rest left down in soft loose curls; (3) low ponytail at the nape tied with a pink scrunchie, a few loose face-framing strands (same as her suit hairstyle). Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_2` — H03 포니 × 웨이브 · H04 사이드 포니테일 · H05 하이 트윈 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) mid-height ponytail with big soft waves in the tail, using pink scrunchies or pink and white ribbons; (2) single side ponytail tied above one ear, tail falling over the shoulder, using pink scrunchies or pink and white ribbons; (3) high twin ponytails on both sides of the head, long tails, using pink scrunchies or pink and white ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_3` — H06 루즈 사이드 트위스트 · H07 사이드 로프 브레이드 · H08 트윈 브레이드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) loose two-strand twist gathered to one side and falling over the shoulder; (2) one thick braid starting near the ear and falling over the shoulder to the chest; (3) two low braids, one on each side, falling in front of the shoulders, using pink scrunchies or pink and white ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_4` — H09 하프 업 브레이드 · H10 미디엄 웨이브 · H11 루즈 & 플로잉

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) thin braids running along both sides of the head like a crown and joined at the back, the rest left down; (2) hair worn down with soft medium waves all the way to the ends; (3) all hair let down, long and flowing, no ties, using pink scrunchies or pink and white ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_5` — H12 탑 액세서리 · H13 리본 하프 업 · H14 프렌치 트위스트

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) hair worn down; the white frilled maid headband with a larger pink ribbon added on top; (2) half-up style tied at the back with a long ribbon whose ends hang down, using pink scrunchies or pink and white ribbons; (3) elegant vertical French twist updo at the back of the head, neat and smooth. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_6` — H15 쿠루린파 업 · H16 사이드 시뇽 · H17 풀 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) low loose updo made by flipping and tucking the hair inward at the nape; (2) low chignon bun placed at one side of the nape; (3) all hair gathered into one round bun high on the back of the head. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_7` — H18 탑 노트 · H19 브레이디드 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) messy high top knot on the crown with loose spiky ends; (2) braid wrapped around the head into a bun at the back, crown-braid look. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_8` — H20 울프컷 · H21 비대칭 단발 · H22 로우 메시 번

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) shoulder-length layered wolf cut in ash-beige hair, choppy feathered layers, neat bangs kept, white frilled maid headband and the white ribbon over the left ear kept; (2) chin-length asymmetric bob in ash-beige hair, neat bangs, white frilled maid headband and the white ribbon over the left ear kept; (3) loose messy bun low at the nape tied with a pink scrunchie, soft strands falling around the face, white frilled maid headband kept. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_9` — H23 트위스트 업 · H24 투사이드 업 · H25 로우 트윈테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x3 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) hair swept back off the face, thick rope-twisted sections wrapped around the head like a crown and pinned into a neat twist at the back, no braids, white frilled maid headband kept; (2) two small high side tails made from the top section only with pink and white ribbons, the rest left down long, white frilled maid headband kept; (3) two low twin tails tied just below the ears, tails resting on the chest, white frilled maid headband kept, using pink scrunchies or pink and white ribbons. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_10` — H26 루즈 드릴 트윈테일 · H27 브레이드 헤어밴드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) twin tails tied at mid-height, each tail falling in big loose spiral curls, white frilled maid headband kept, using pink scrunchies or pink and white ribbons; (2) a thin French braid running across the head from ear to ear placed just behind her white frilled maid headband, the rest of the ash-beige hair left down long, white ribbon over the left ear kept. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

### `moa_hair_11` — H28 피시테일 브레이드 · H29 하이 포니테일

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 2x2 hairstyle reference sheet of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Top row: chest-up bust shots in three-quarter front view. Bottom row: the SAME hairstyles seen from behind in three-quarter rear view so the arrangement is clear. Columns from left to right: (1) one loose fishtail braid with a fine herringbone weave, draped over one shoulder, white frilled maid headband kept, using pink scrunchies or pink and white ribbons; (2) one high ponytail tied at the crown with a pink scrunchie, the long ash-beige tail swinging down the back, white frilled maid headband and the thin white ribbon over the left ear kept. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle changes. Plain light gray background in every cell, even spacing, no borders, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband
```

## 선택 — 3×3 헤어 카탈로그 포스터

H20~H28 아홉 가지를 한 장에 모은 포스터입니다. 아홉 그림마다 앞 바스트업 + 다른 표정 + 오른쪽 아래 둥근 뒷모습 확대, 아래 띠는 비워 둡니다.
머리 이름은 그림에 넣지 않고 `hair.html`의 **3×3 시트 보기**가 붙입니다. 잘라 쓰는 용도가 아니라 미리보기·홍보용입니다.

### `haru_hair_catalog` — H20 울프컷 · H21 비대칭 단발 · H22 로우 메시 번 · H23 트위스트 업 · H24 투사이드 업 · H25 로우 트윈테일 · H26 루즈 드릴 트윈테일 · H27 브레이드 헤어밴드 · H28 피시테일 브레이드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 3x3 hairstyle catalog poster of ONE character: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Each of the nine cells is a chest-up bust shot in three-quarter front view with a different hairstyle and a different facial expression, and a small white-bordered circular inset at the lower right of the cell showing the SAME hairstyle from behind (rear view close-up of the back of the head). Leave an empty solid dark brown band along the bottom of every cell with nothing written in it. Cells from top-left to bottom-right: (1) shoulder-length layered wolf cut, choppy feathered layers framing the face, wispy ends at the nape, keeping her two small round buns on top and the ahoge, the navy streak running down the center of the layered bangs, expression: confident grin; (2) chin-length asymmetric bob, one side slightly longer, keeping her two small round buns on top and the ahoge, the navy streak down the center of the bangs and the center of the back, expression: shy smile with a faint blush; (3) loose messy bun low at the nape tied with a lavender scrunchie (her two top buns let down for this style), the navy streak twisting into the low bun, soft strands falling around the face, ahoge kept, expression: playful wink; (4) hair swept back off the face, thick rope-twisted sections wrapped around the head like a crown and pinned into a neat twist at the back, no braids, the navy streak running through the twists, ahoge kept, expression: eyes closed, calm smile; (5) her two top buns replaced by two small high side tails made from the top section, the rest left down long, the navy streak visible in the left tail, navy and lavender hair ties, ahoge kept, expression: surprised with a small open mouth; (6) two low twin tails tied just below the ears, tails resting on the chest, the navy streak continuing into the left tail, ahoge kept, her two top buns kept, using navy and lavender hair ties or ribbons, expression: gentle smile; (7) twin tails tied at mid-height, each tail falling in big loose spiral curls, the navy streak spiraling through the left curl, ahoge kept, using navy and lavender hair ties or ribbons, expression: cheerful open-mouth laugh; (8) a thin French braid running across the head from ear to ear like a headband just behind her bangs, her two small buns and the ahoge kept above it, the rest left down long, the navy streak woven into the braid, expression: slight pout; (9) one loose fishtail braid with a fine herringbone weave, draped over one shoulder, the navy streak woven through the braid, ahoge kept, using navy and lavender hair ties or ribbons, expression: thoughtful look, hand near the cheek. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle and expression change. Plain warm cream background, thin dark dividing lines between cells, no text, no labels, no letters.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, written labels, captions, hairstyle names, numbers
```

### `sia_hair_catalog` — H20 울프컷 · H21 비대칭 단발 · H22 로우 메시 번 · H23 트위스트 업 · H24 투사이드 업 · H25 로우 트윈테일 · H26 루즈 드릴 트윈테일 · H27 브레이드 헤어밴드 · H28 피시테일 브레이드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 3x3 hairstyle catalog poster of ONE character: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Each of the nine cells is a chest-up bust shot in three-quarter front view with a different hairstyle and a different facial expression, and a small white-bordered circular inset at the lower right of the cell showing the SAME hairstyle from behind (rear view close-up of the back of the head). Leave an empty solid dark brown band along the bottom of every cell with nothing written in it. Cells from top-left to bottom-right: (1) shoulder-length layered wolf cut in jet-black hair, choppy feathered layers, side-swept bangs parted on the same side as her canon hair, the two thin face-framing strands kept, silver earrings visible, expression: confident grin; (2) chin-length asymmetric bob in jet-black hair, the longer side on the same side her bangs sweep to, silver earrings clearly visible, no headdress, expression: shy smile with a faint blush; (3) loose messy bun low at the nape tied with a soft gray scrunchie, soft strands falling around the face, silver earrings visible, never white frills, expression: playful wink; (4) hair swept back off the face, thick rope-twisted sections wrapped around the head like a crown and pinned into a neat twist at the back, no braids, silver earrings visible, expression: eyes closed, calm smile; (5) two small high side tails made from the top section only with plain charcoal hair ties, the rest left down long, never white frills, never a maid headband, expression: surprised with a small open mouth; (6) two low twin tails tied just below the ears, tails resting on the chest, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband, expression: gentle smile; (7) twin tails tied at mid-height, each tail falling in big loose spiral curls, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband, expression: cheerful open-mouth laugh; (8) a thin French braid running across the head from ear to ear like a headband, jet-black hair, the rest left down long, the braid itself is the only hair accessory — never white frills, never a maid headband, expression: slight pout; (9) one loose fishtail braid with a fine herringbone weave, draped over one shoulder, bangs parted on the same side as canon, using plain charcoal or soft gray hair ties, a small gray hair clip, or a soft gray ribbon matching her collar bow — never white frills, never a maid headband, expression: thoughtful look, hand near the cheek. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle and expression change. Plain warm cream background, thin dark dividing lines between cells, no text, no labels, no letters.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills, written labels, captions, hairstyle names, numbers
```

### `moa_hair_catalog` — H20 울프컷 · H21 비대칭 단발 · H22 로우 메시 번 · H23 트위스트 업 · H24 투사이드 업 · H25 로우 트윈테일 · H26 루즈 드릴 트윈테일 · H27 브레이드 헤어밴드 · H28 피시테일 브레이드

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, cheerful comedy mood, no readable text, no letters, no words. A 3x3 hairstyle catalog poster of ONE character: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Each of the nine cells is a chest-up bust shot in three-quarter front view with a different hairstyle and a different facial expression, and a small white-bordered circular inset at the lower right of the cell showing the SAME hairstyle from behind (rear view close-up of the back of the head). Leave an empty solid dark brown band along the bottom of every cell with nothing written in it. Cells from top-left to bottom-right: (1) shoulder-length layered wolf cut in ash-beige hair, choppy feathered layers, neat bangs kept, white frilled maid headband and the white ribbon over the left ear kept, expression: confident grin; (2) chin-length asymmetric bob in ash-beige hair, neat bangs, white frilled maid headband and the white ribbon over the left ear kept, expression: shy smile with a faint blush; (3) loose messy bun low at the nape tied with a pink scrunchie, soft strands falling around the face, white frilled maid headband kept, expression: playful wink; (4) hair swept back off the face, thick rope-twisted sections wrapped around the head like a crown and pinned into a neat twist at the back, no braids, white frilled maid headband kept, expression: eyes closed, calm smile; (5) two small high side tails made from the top section only with pink and white ribbons, the rest left down long, white frilled maid headband kept, expression: surprised with a small open mouth; (6) two low twin tails tied just below the ears, tails resting on the chest, white frilled maid headband kept, using pink scrunchies or pink and white ribbons, expression: gentle smile; (7) twin tails tied at mid-height, each tail falling in big loose spiral curls, white frilled maid headband kept, using pink scrunchies or pink and white ribbons, expression: cheerful open-mouth laugh; (8) a thin French braid running across the head from ear to ear placed just behind her white frilled maid headband, the rest of the ash-beige hair left down long, white ribbon over the left ear kept, expression: slight pout; (9) one loose fishtail braid with a fine herringbone weave, draped over one shoulder, white frilled maid headband kept, using pink scrunchies or pink and white ribbons, expression: thoughtful look, hand near the cheek. Same face, same eye color, same hair color, same outfit and same size in every cell; only the hairstyle and expression change. Plain warm cream background, thin dark dividing lines between cells, no text, no labels, no letters.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband, written labels, captions, hairstyle names, numbers
```

## 헤어스타일 설정 스타일 가이드 (G1·G2)

2026-11-30 받은 참고 그림 2장(캐릭터 설정 시트·머리 바꾸기 스케치)에서 배치 방식만 가져왔다. 그림 속 인물·의상·글자·숫자·말풍선은 쓰지 않는다. 원본의 안경과 일자 앞머리는 캐릭터 고정값과 부딪혀 옆 땋은 머리·손으로 넘긴 정본으로 바꿨다.

- **G1 설정 시트형** — 전신 뒷모습 1(머리 길이·흐름) + 옆모습 상반신 1 + 얼굴 확대 2(다른 표정). 머리가 어깨·등으로 어떻게 떨어지는지 한 장에서 본다.
- **G2 변신 스케치형** — 4컷 스케치 — ① H29 하이 포니테일을 묶는 순간(머리끈을 입에 문 옆모습) ② H21 단발 ③ H00 정본을 손으로 넘김 ④ H07 옆 땋은 머리. 같은 사람이 머리만 바꾸는 과정을 보여 준다.

받은 그림은 `images/_sheets/hair/guide/`에 둡니다. 그림 안 글자·숫자·말풍선이 생기면 다시 뽑습니다.

### `haru_hair_guide_G1` — 하루 · G1 설정 시트형 (H00)

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, no readable text, no letters, no numbers, no words, no logos, no speech bubbles. A hairstyle setting sheet of ONE adult character on a plain white background: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Hairstyle: long straight pink hair to the waist with two round messy hair buns on top of the head. Layout: (1) large full-body view from directly behind, standing with one hand on the hip, so the full length and flow of the hair down the back is clear; (2) chest-up side profile on the left, calm smile; (3) two head-and-shoulders close-ups on the right, one surprised with a small sparkle effect, one flustered with a sweat drop, hair falling over the shoulders. Same face, same hair color and same outfit in every view. Generous white space, no frames, no title, no big numbers, no name text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, speech bubbles, sound effect text, big numbers, name logo, glasses
```

### `haru_hair_guide_G2` — 하루 · G2 변신 스케치형 (H29 · H21 · H00 · H07)

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, no readable text, no letters, no numbers, no words, no logos, no speech bubbles. A four-panel hairstyle sketch page of ONE adult character on a plain white background, light flat colors, loose clean outlines: Haru, a cute anime girl lab assistant, pink hair with navy blue streaks (a thick navy streak down the center of the bangs and a navy streak down the center of the back hair), a small ahoge, big bright blue eyes, light peach skin, lavender hoodie with white drawstrings over a white t-shirt, under an open white lab coat. Panel 1 (top left): side view, both arms raised, gathering the hair into a high ponytail at the crown, a hair tie held in the mouth — the moment of tying (one high ponytail tied at the crown just behind her two small round buns, the navy streak running down the middle of the tail, ahoge kept, using navy and lavender hair ties or ribbons). Panel 2 (top right): chest-up front view with chin-length asymmetric bob, one side slightly longer, keeping her two small round buns on top and the ahoge, the navy streak down the center of the bangs and the center of the back, calm look. Panel 3 (bottom left): chest-up, the canon hair let down (long straight pink hair to the waist with two round messy hair buns on top of the head), brushing the bangs aside with fingers, surprised look. Panel 4 (bottom right): chest-up three-quarter view, one thick braid starting near the ear and falling over the shoulder to the chest, tucking hair behind the ear, shy look. Same face, same eye color and same hair color in all four panels. No speech bubbles, no sound effects, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, speech bubbles, sound effect text, big numbers, name logo, glasses
```

### `sia_hair_guide_G1` — 시아 · G1 설정 시트형 (H00)

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, no readable text, no letters, no numbers, no words, no logos, no speech bubbles. A hairstyle setting sheet of ONE adult character on a plain white background: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Hairstyle: long straight jet-black hair reaching the waist, no headdress. Layout: (1) large full-body view from directly behind, standing with one hand on the hip, so the full length and flow of the hair down the back is clear; (2) chest-up side profile on the left, calm smile; (3) two head-and-shoulders close-ups on the right, one surprised with a small sparkle effect, one flustered with a sweat drop, hair falling over the shoulders. Same face, same hair color and same outfit in every view. Generous white space, no frames, no title, no big numbers, no name text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills, speech bubbles, sound effect text, big numbers, name logo, glasses
```

### `sia_hair_guide_G2` — 시아 · G2 변신 스케치형 (H29 · H21 · H00 · H07)

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, no readable text, no letters, no numbers, no words, no logos, no speech bubbles. A four-panel hairstyle sketch page of ONE adult character on a plain white background, light flat colors, loose clean outlines: Sia, a calm anime girl maid intern, jet-black hair with side-swept bangs and two thin strands framing the face, calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, long-sleeved charcoal-black maid dress with white lace cuffs, white high collar with a large soft gray bow, no glasses. Panel 1 (top left): side view, both arms raised, gathering the hair into a high ponytail at the crown, a hair tie held in the mouth — the moment of tying (one high ponytail tied at the crown, the long jet-black tail swinging down the back, side-swept bangs and the two thin face-framing strands kept, silver earrings visible, using plain charcoal or soft gray hair ties). Panel 2 (top right): chest-up front view with chin-length asymmetric bob in jet-black hair, the longer side on the same side her bangs sweep to, silver earrings clearly visible, no headdress, calm look. Panel 3 (bottom left): chest-up, the canon hair let down (long straight jet-black hair reaching the waist, no headdress), brushing the bangs aside with fingers, surprised look. Panel 4 (bottom right): chest-up three-quarter view, one thick braid starting near the ear and falling over the shoulder to the chest, tucking hair behind the ear, shy look. Same face, same eye color and same hair color in all four panels. No speech bubbles, no sound effects, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, maid headband, white frills, speech bubbles, sound effect text, big numbers, name logo, glasses
```

### `moa_hair_guide_G1` — 모아 · G1 설정 시트형 (H00)

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, no readable text, no letters, no numbers, no words, no logos, no speech bubbles. A hairstyle setting sheet of ONE adult character on a plain white background: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Hairstyle: long ash-beige hair reaching the waist with soft wavy ends. Layout: (1) large full-body view from directly behind, standing with one hand on the hip, so the full length and flow of the hair down the back is clear; (2) chest-up side profile on the left, calm smile; (3) two head-and-shoulders close-ups on the right, one surprised with a small sparkle effect, one flustered with a sweat drop, hair falling over the shoulders. Same face, same hair color and same outfit in every view. Generous white space, no frames, no title, no big numbers, no name text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband, speech bubbles, sound effect text, big numbers, name logo, glasses
```

### `moa_hair_guide_G2` — 모아 · G2 변신 스케치형 (H29 · H21 · H00 · H07)

```
detailed 16-bit SNES-era pixel art, limited palette, crisp pixels, dithering shading, thick dark outlines, no readable text, no letters, no numbers, no words, no logos, no speech bubbles. A four-panel hairstyle sketch page of ONE adult character on a plain white background, light flat colors, loose clean outlines: Moa, a gentle cheerful anime girl maid intern, ash-beige hair with neat bangs, white frilled maid headband with a thin white ribbon over the left ear, big round amber-brown eyes, light peach skin with soft blush, white shirt with a red and navy plaid bow tie, camel knit cardigan, white frilled apron, no glasses. Panel 1 (top left): side view, both arms raised, gathering the hair into a high ponytail at the crown, a hair tie held in the mouth — the moment of tying (one high ponytail tied at the crown with a pink scrunchie, the long ash-beige tail swinging down the back, white frilled maid headband and the thin white ribbon over the left ear kept). Panel 2 (top right): chest-up front view with chin-length asymmetric bob in ash-beige hair, neat bangs, white frilled maid headband and the white ribbon over the left ear kept, calm look. Panel 3 (bottom left): chest-up, the canon hair let down (long ash-beige hair reaching the waist with soft wavy ends), brushing the bangs aside with fingers, surprised look. Panel 4 (bottom right): chest-up three-quarter view, one thick braid starting near the ear and falling over the shoulder to the chest, tucking hair behind the ear, shy look. Same face, same eye color and same hair color in all four panels. No speech bubbles, no sound effects, no text.
```

Negative:
```
blurry, smooth vector art, 3D render, photorealistic, anti-aliased painting, inconsistent character, off-model, text, letters, watermark, labels, multiple different characters, different face in each cell, changed eye color, changed hair color, missing headband, speech bubbles, sound effect text, big numbers, name logo, glasses
```
