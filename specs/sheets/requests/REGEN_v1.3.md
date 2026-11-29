# 재생성 3장 — 설정 시트 v1.3

세 장 모두 **새 Genspark 대화**에서 한 장씩 만듭니다. 같은 대화에서 이어 요청하면 앞 그림의 체형·화풍을 따라가기 쉽습니다.

## 첫 메시지 앞에 붙일 말
첨부한 그림의 캐릭터를 같은 얼굴·머리·옷 색으로, 아래 영어 프롬프트대로 한 장 그려 줘. 글자·숫자·이름은 넣지 마.

## 1. 박사 · S1 기본 설정 시트 · 3D판 (권장)
- 고친 이유: 3D판이 꼬마 체형으로 나옴 → 성인 비율 문장을 앞에 세우고, 꼬마 원본 시트 대신 이번에 잘 나온 벡터판 설정 시트를 첨부
- 비율 4:5 · 저장 이름 `SH1_ref_3d.png` (폴더 `images/sheets/doctor/`)
- 첨부: 1) `images/_sheets/sheets/doctor/SH1_ref_vector.png` → https://adminmrobo.github.io/fruitfly-lab-expressions/images/_sheets/sheets/doctor/SH1_ref_vector.png 2) `images/doctor/E13_neutral.png` → https://adminmrobo.github.io/fruitfly-lab-expressions/images/doctor/E13_neutral.png

```
Vertical 4:5 character reference sheet on a warm off-white background, organized into rounded rectangular sections with thin brown header bars. Character: the Professor, a tall slim adult man in his late twenties with realistic adult body proportions: the head is about one seventh of the total height, long legs, broad shoulders, adult neck and adult face shape, NOT chibi, NOT a child, NOT a big-headed mascot, dark charcoal spiky hair with a single white streak at the front and a small low ponytail at the back, very thick bold black eyebrows, teal-framed rectangular glasses, small dark eyes, light peach skin, white lab coat over a black vest, white shirt, black tie, black slacks and black shoes. Top-left: a basic profile card shown as an empty light panel with blank ruled lines. Top-right: five full-body standing views in a row on one shared ground line, same height and scale: front, side, back, front three-quarter, rear three-quarter. Second row left: five head shots: front, 45-degree, side profile, slightly from above, slightly from below. Second row right: five head-and-shoulders expressions: neutral, gentle smile, serious, surprised, troubled. Third row: hair details from front, side and back; close-up crops of the eyes, eyebrows, nose, mouth and ear; two skin swatches of the cheek and the back of the hand. Fourth row: body detail crops of the shoulders, torso, back, legs and hands. Bottom row: five everyday scenes of the same character: relaxing in loungewear on a sofa, a casual outfit outdoors, holding a coffee cup in a cafe, working at a laptop in a bright lab, a travel outfit with a backpack in front of mountains; in these scenes he wears simple everyday clothes in charcoal, white and teal while hair, face and eye color stay unchanged. Style: stylized 3D animated-film character render of an adult lead character (adult proportions like a feature film adult hero, not a kids' mascot), soft studio lighting, smooth shading, rounded friendly forms, the same character design translated faithfully into 3D. the same single character in every section, identical face, hair and outfit colors as the reference image, no readable text anywhere, every section title bar, caption tag and name strip is left blank as an empty pale bar, no letters, no words, no numbers, no logo, no watermark
```
네거티브:
```
text, letters, words, numbers, captions, labels, name, watermark, logo, signature, school uniform, sailor collar, revealing clothes, cleavage, childlike body, copy of an existing anime character, famous character design, extra fingers, deformed hands, extra limbs, three arms, different person in each section, inconsistent character, off-model, pixel art, flat 2D illustration, photorealistic photo, uncanny realistic skin pores, missing glasses, round glasses, missing white streak, beard, mustache, elderly man, chibi proportions, big head, chibi, super deformed, big head, oversized head, short legs, toddler proportions, child body, mascot proportions, bobblehead
```

## 2. 주판봇 · S3 연대별 화풍 4분할 (선택)
- 고친 이유: 네 연대가 거의 같은 화풍 → 연대마다 색·선·그림자·빛을 뚜렷이 다르게 지시하고, 원본 시트는 빼고 표정 그림 한 장만 첨부(원본 화풍을 덜 따라가게)
- 비율 2:3 · 저장 이름 `SH3_eras.png` (폴더 `images/sheets/jupanbot/`)
- 첨부: 1) `images/jupanbot/E13_neutral.png` → https://adminmrobo.github.io/fruitfly-lab-expressions/images/jupanbot/E13_neutral.png

```
Vertical 2:3 comparison image divided into a 2 by 2 grid with thick black borders; above each panel a blank white label strip. All four panels show the exact same bust-up of the same character in the same pose, three-quarter view facing left, a slightly worried soft smile, plain white background. Character: AbaBot, a friendly retro computer robot shaped like a rounded beige box CRT monitor with thick clean dark brown outlines, a large dark green screen face showing eyes and mouth made only of mint-green pixel blocks, a short square antenna base with a thin rod topped by one small reddish-brown abacus bead, gray segmented arms with round gray mitten hands, no legs, two dark gray caterpillar tracks underneath. Each of the four panels must look clearly different, as if drawn by animation studios from four different decades; never reuse the same rendering in two panels. Upper left, 1980s TV anime cel: muted washed-out film colors with a slight yellow tint, visible film grain, rough hand-inked uneven outlines, heavy hard-edged dark shadows covering about a third of the form, small hatching lines, slightly soft focus. Upper right, 1990s anime cel: strongly saturated colors, thick bold outlines, glossy airbrushed highlights and big shiny reflections, high-contrast two-tone cel shading. Lower left, 2000s digital anime: crisp clean thin uniform lines, bright flat digital colors, small simple shadow shapes, no grain, no gradients. Lower right, 2010s modern anime: soft bloom lighting and glow, pastel palette, very thin delicate lines, smooth gradients on the surfaces, gentle rim light. Keep the same outfit, hair design and colors in all four eras. no readable text anywhere, every section title bar, caption tag and name strip is left blank as an empty pale bar, no letters, no words, no numbers, no logo, no watermark
```
네거티브:
```
text, letters, words, numbers, captions, labels, name, watermark, logo, signature, school uniform, sailor collar, revealing clothes, cleavage, childlike body, copy of an existing anime character, famous character design, extra fingers, deformed hands, extra limbs, three arms, different person in each section, inconsistent character, off-model, pixel art, photorealistic, 3D render, different pose between panels, different outfit between panels, legs, feet, human face, round ball on the antenna, gold coins, dollar sign, identical rendering in all panels, same coloring in every panel, same line weight in every panel
```

## 3. 초파리 · S3 연대별 화풍 4분할 (선택)
- 고친 이유: 주판봇과 같은 이유, 같은 방식으로 고침
- 비율 2:3 · 저장 이름 `SH3_eras.png` (폴더 `images/sheets/fruitfly/`)
- 첨부: 1) `images/fruitfly/E13_neutral.png` → https://adminmrobo.github.io/fruitfly-lab-expressions/images/fruitfly/E13_neutral.png

```
Vertical 2:3 comparison image divided into a 2 by 2 grid with thick black borders; above each panel a blank white label strip. All four panels show the exact same bust-up of the same character in the same pose, three-quarter view facing left, a slightly worried soft smile, plain white background. Character: the Fruit Fly, a tiny expressive cartoon fruit fly researcher with a dark charcoal-black segmented insect body, large glossy red compound eyes, a retro dark blue helmet with a yellow-white center stripe and small round side bolts, colorful dangling cables in magenta, purple and blue curving from the back of the helmet, a tiny white lab coat over a black vest, translucent veined wings, six thin black legs with the front pair used like hands. Each of the four panels must look clearly different, as if drawn by animation studios from four different decades; never reuse the same rendering in two panels. Upper left, 1980s TV anime cel: muted washed-out film colors with a slight yellow tint, visible film grain, rough hand-inked uneven outlines, heavy hard-edged dark shadows covering about a third of the form, small hatching lines, slightly soft focus. Upper right, 1990s anime cel: strongly saturated colors, thick bold outlines, glossy airbrushed highlights and big shiny reflections, high-contrast two-tone cel shading. Lower left, 2000s digital anime: crisp clean thin uniform lines, bright flat digital colors, small simple shadow shapes, no grain, no gradients. Lower right, 2010s modern anime: soft bloom lighting and glow, pastel palette, very thin delicate lines, smooth gradients on the surfaces, gentle rim light. Keep the same outfit, hair design and colors in all four eras. no readable text anywhere, every section title bar, caption tag and name strip is left blank as an empty pale bar, no letters, no words, no numbers, no logo, no watermark
```
네거티브:
```
text, letters, words, numbers, captions, labels, name, watermark, logo, signature, school uniform, sailor collar, revealing clothes, cleavage, childlike body, copy of an existing anime character, famous character design, extra fingers, deformed hands, extra limbs, three arms, different person in each section, inconsistent character, off-model, pixel art, photorealistic, 3D render, different pose between panels, different outfit between panels, human body, human face, missing helmet, blue eyes, mosquito, bee, identical rendering in all panels, same coloring in every panel, same line weight in every panel
```

## 받은 뒤 확인
1. 박사: 머리가 키의 1/7 안팎인 성인 비율인가, 흰 줄·꽁지머리·청록 사각 안경이 그대로인가
2. 주판봇·초파리: 네 그림이 색·선 굵기·그림자·빛에서 서로 확실히 다른가
3. 그림 안에 글자·숫자가 없는가