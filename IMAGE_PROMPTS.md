# 이미지 프롬프트 — 해 보면서 배우는 파이썬 라이브러리

그림은 모두 **16비트 RPG 픽셀아트**이고, 배경은 **낮의 하얀 연구실**이에요. 받은 그림은 아래 이름으로 저장해 넣고 `python build/build.py`를 다시 실행하면 페이지에 자동으로 나타납니다. 그림이 없는 동안에는 캐릭터 팩 초상으로 만든 임시 표지가 보이고, 장면 자리는 비어 있어요.

## 0. 만드는 순서와 저장 이름

| 순서 | 파일 (저장 위치) | 크기 | 쓰이는 곳 |
|---|---|---|---|
| 1 | `assets/hero/cover.webp` | 1600×900 | 처음 화면 표지 (먼저 받아 그림체를 확인) |
| 2 | `assets/hero/og.jpg` | 1200×630 | 공유 미리보기 (표지에서 잘라 만듦, 새로 그리지 않음) |
| 3 | `assets/scenes/p1.webp` ~ `p3.webp` | 1200×800 | 1막 각 부 머리 (하루) |
| 4 | `assets/scenes/exam1.webp` | 1200×800 | 초파리 연구원의 쪽지시험 |
| 5 | `assets/scenes/p4.webp` ~ `p6.webp` | 1200×800 | 2막 각 부 머리 (모아) |
| 6 | `assets/scenes/exam2.webp` | 1200×800 | 주판봇의 실습시험 |
| 7 | `assets/scenes/p7.webp` ~ `p9.webp` | 1200×800 | 3막 각 부 머리 (시아) |
| 8 | `assets/scenes/exam3.webp` | 1200×800 | 박사의 졸업시험 |

- 받은 표지는 LANCZOS로 1600×900 WebP(220 KB 이하), 장면은 1200×800 WebP(180 KB 이하)로 줄여 넣어요.
- 요청할 때는 표지를 먼저 받고, 나머지 요청에 표지를 참고 그림으로 함께 올려 그림체를 맞춰요. 캐릭터 초상(`assets/chars/*.webp`)도 함께 올리면 얼굴이 덜 바뀌어요.
- 한 번에 3~5장씩, 같은 비율끼리 요청해요.

## 1. 공통 문장 (모든 요청 맨 앞에 붙이기)

```
High-resolution 16-bit RPG style pixel art, drawn natively at 1600px+ width with small, dense pixels
(faces, hands and props finely detailed), cute chibi proportions, bold dark outline (#1d1a22),
2-3 tone shading with small highlights. Bright daytime research lab: large windows with natural light,
white walls, light lavender, mint and pink props, bright mid tones. Small accent colors magenta #9b3fb5
and green #13733a on test tubes, monitors and signal lamps.
No text, no letters, no numbers, no logos, no brand names anywhere (blank screens, blank boards, blank labels).
```

## 2. 캐릭터 고정 외형 (나오는 캐릭터만 골라 붙이기)

| 캐릭터 | 외형 (바꾸지 않음) |
|---|---|
| 박사 | chibi scientist with round glasses, black hair with one white streak, white lab coat over a black vest and tie, big confident smile |
| 하루 (조수) | girl researcher with pink hair in two round buns and a navy streak, blue eyes, lavender hoodie under a white lab coat, jeans |
| 모아 (인턴) | gentle girl maid intern, long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, amber-brown eyes, red and navy plaid bow tie, camel knit cardigan, white frilled apron, black skirt |
| 시아 (인턴) | calm girl maid intern, long straight jet-black hair with side-swept bangs, no headdress, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron |
| 초파리 연구원 | anthropomorphic fruit fly, black body, big red compound eyes, blue helmet with gold stripe and pink-blue cables, white lab coat, transparent wings, holding a magnifying glass and a blank clipboard |
| 주판봇 | JUPANBOT, a cute retro computer robot: boxy beige CRT-monitor body with rounded corners and thick dark brown outlines, a large dark green screen face drawn only with simple mint-green pixel blocks, a short thin antenna topped with one tiny red-brown abacus bead, gray segmented arms with rounded mitten hands, two small dark gray tank treads instead of legs, holding a small wooden abacus |
| X1 · X2 · X3 | cute solid dark navy-black silhouettes with a thin purple rim light, two round white dot eyes, pink blush pixels, not scary; one accessory each: X1 a pink ribbon, X2 teal glasses glint, X3 a small yellow bell. Sitting at student desks |

## 3. 그림마다 장면

**표지 `cover.webp` (1600×900)**
```
[공통] Wide scene: a bright classroom corner of the lab. In the back, a big wall cabinet of many small drawers,
each drawer marked only with a simple pixel icon (calculator, dice, calendar, folder, table grid, bar chart,
globe, database cylinder, gear, image frame, sound wave, rocket) - no text. In the front row, X1, X2, X3 sit at
small desks with open laptops, looking up excited. Haru, Moa and Sia stand at the front like three teachers
(Haru holding an open toolbox, Moa holding a tray with a teapot and a small chart card, Sia holding a neat binder).
On the right side, the three examiners watch: the fruit fly researcher with a clipboard, JUPANBOT with its abacus
and a thinking pixel face, the scientist with arms crossed and a proud smile. Leave the upper-left third
relatively calm for the page title area.
[외형: 9명 모두]
```

**1부 `p1.webp` — 설치 없이 바로 쓰는 도구**
```
[공통] Haru opens a big red toolbox on a lab table; tools float out as pixel icons: a calculator, a pair of dice,
a small calendar, a folder with a path arrow, a tiny bar of averages. X1 points at the dice, X3 sparkles.
A small sign-shaped plaque on the toolbox is blank. [외형: 하루, X1, X3]
```

**2부 `p2.webp` — 글자와 기록 정리하기**
```
[공통] Haru at a long desk sorting paper slips: a magnifier highlights a phone-number-shaped row of blank blocks,
a tally counter clicks, a parcel box being wrapped (packing data), a ledger sheet with blank grid lines.
X2 stacks slips into labeled-by-color trays (no text). [외형: 하루, X2]
```

**3부 `p3.webp` — 라이브러리를 들여오는 법**
```
[공통] A delivery scene: a conveyor brings small wrapped packages into three separate little glass rooms
(virtual environments), each room a different pastel color. Haru checks a package label (blank) against a
clipboard with a careful face; X3 looks shocked at a package with a crooked, misspelled-looking pixel scribble
(no real letters) - a fake package being stopped at the door. [외형: 하루, X3]
```

**쪽지시험 `exam1.webp`**
```
[공통] Quiz time: the fruit fly researcher stands at the front holding a blank clipboard and pointing,
arms half-crossed, sharp but fair expression. X1, X2, X3 at desks with blank answer sheets, one sweating,
one thinking, one confident. Haru watches gently from the side. [외형: 초파리 연구원, 하루, X1~X3]
```

**4부 `p4.webp` — 숫자와 표**
```
[공통] Moa serves tea next to a big glowing table made of colored blocks (rows and columns only, no numbers);
one column lights up green as it is summed. A tray of neatly lined number tiles (blank) represents an array.
X1 looks closely at the table. [외형: 모아, X1]
```

**5부 `p5.webp` — 그래프로 보기**
```
[공통] Moa presents three easels side by side: a line chart, a box plot and a scatter plot (shapes only,
no axis numbers, no text). One easel chart seems to move with small sparkle marks. X2 holds a pointer,
X3 claps. [외형: 모아, X2, X3]
```

**6부 `p6.webp` — 웹과 파일과 데이터베이스**
```
[공통] A tidy pipeline across the lab: a window shaped like a web page (blank blocks) sends a paper,
a pair of scissors cuts out a price tag shape (blank), the tag drops into a small safe-like database cylinder,
and a spreadsheet sheet (green grid, no text) comes out the other end. Moa guides with a cheerful raised finger.
A small "stop and check" pixel icon (hand gesture, no text) near the web window. [외형: 모아, X1]
```

**실습시험 `exam2.webp`**
```
[공통] Practical exam: JUPANBOT sits behind a desk with its abacus, its green screen face showing a confident
calculating pixel face; in front of it, sealed envelopes and a covered monitor (results hidden).
X1, X2, X3 write predictions on blank cards. Moa cheers from the side with both fists. [외형: 주판봇, 모아, X1~X3]
```

**7부 `p7.webp` — 기계에게 배우게 하기**
```
[공통] Sia stands calmly by a whiteboard showing dots and one straight trend line (no numbers), and next to it
a small forest of pixel decision trees growing one after another. On a side table, a stack of practice papers
and a separate sealed envelope of test papers. X3 tries to peek at the sealed envelope; Sia stops it with a
calm raised hand. [외형: 시아, X3]
```

**8부 `p8.webp` — 글자·그림·소리 다루기**
```
[공통] Three stations: a sentence ribbon being cut into small word cards, a photo frame that is zoomed in to show
it is made of tiny colored squares, and a speaker emitting a wave drawn as a dotted line. Sia stands between
them, half-yawning while holding a neat binder. X2 looks amazed at the zoomed photo. [외형: 시아, X2]
```

**9부 `p9.webp` — 만들어서 내보내기**
```
[공통] A small shop window opens in the lab wall (an API service window with a bell), a monitor shows a
simple dashboard with a slider (no text), an alarm clock rings beside a stack of reports, and a test stand
shows two green check lamps and one red lamp. Sia checks items on a binder; X1, X2, X3 celebrate. [외형: 시아, X1~X3]
```

**졸업시험 `exam3.webp`**
```
[공통] Graduation exam: the scientist stands at a podium with a blank scroll, kind but serious, one hand on chin.
X1, X2, X3 in small graduation caps hold blank cards. In the background, Haru, Moa, Sia, the fruit fly researcher
and JUPANBOT watch and cheer. Bright, warm, celebratory daytime light. [외형: 9명 모두]
```

## 4. 네거티브 (모든 요청 끝에)

```
text, letters, numbers, words, signage, watermark, logo, brand names, realistic photo, 3D render, blurry,
low resolution, large chunky blocky pixels, upscaled tiny sprite, extra fingers, distorted face,
different character design, night scene, dark room, neon, weapons, cigarettes, alcohol, blood,
white round robot head, golden eyes, floating robot, scary silhouettes
```

## 5. 받은 뒤 점검

- 2배로 확대해도 얼굴·손·소품이 세밀한가 (큰 네모 블록이면 다시 요청)
- 글자·숫자·로고가 없는가 (칠판·화면·라벨이 모두 비어 있는가)
- 하루(분홍 머리 두 갈래 번)·모아(흰 머리띠)·시아(머리 장식 없음)·주판봇(베이지 CRT, 초록 화면)의 고정 외형이 맞는가
- X1~X3가 무섭지 않은 실루엣이고 각자 소품 하나만 있는가
