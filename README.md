**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 해 보면서 배우는 파이썬 라이브러리

**하루·모아·시아의 라이브러리 수업 — 9부 · 42장 · 시험 3번 · 부록 도감 251개**

프로그래밍을 처음 배우는 분을 위한 연구실 해설 페이지입니다. 미공개 수강생 X1·X2·X3가 하루(1막)·모아(2막)·시아(3막)에게 배우고, 초파리 연구원(쪽지시험)·주판봇(실습시험)·박사(졸업시험)에게 시험을 봅니다.

장마다 들어 있는 것

- **역할 그림**: 넣는 것 → 라이브러리 → 나오는 것을 3단계로 재생
- **Colab 코드**: 복사해서 새 셀에 붙여 넣으면 파일 없이 실행
- **실제 실행 결과**: 페이지의 출력과 그림은 모두 코드를 실제로 돌린 값
- **생성형 AI 프롬프트**: 코드 만들기용 · 결과 읽기용
- **함정 카드**와 **이 코드에 나온 파이썬 문법** 풀이

부마다 역할 지도, AI 판단 코너(AI가 준 코드에서 이상한 점 찾기), 확인 퀴즈, Colab 노트북이 있고, 마지막 장은 [실전 연습장](practice/index.html)입니다.

- 1막 · 하루: 1부 설치 없이 바로 쓰는 도구 · 2부 글자와 기록 정리하기 · 3부 라이브러리를 들여오는 법
- 2막 · 모아: 4부 숫자와 표 · 5부 그래프로 보기 · 6부 웹과 파일과 데이터베이스
- 3막 · 시아: 7부 기계에게 배우게 하기 · 8부 글자·그림·소리 다루기 · 9부 만들어서 내보내기

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages로 열기

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1~2분 뒤 `https://adminmrobo.github.io/python_library_lab/` 에서 열립니다. 노트북은 `notebooks/partN.ipynb`이고, 페이지의 「Colab에서 열기」 단추로 바로 열 수 있어요.

## 고치고 다시 만들기

장 하나는 `build/cards/NNN_<id>.py` 파일 하나입니다(설명, 코드, 역할 그림, 대사, 프롬프트). 부·시험은 `build/parts.py`, 부록 도감은 `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

그림 요청은 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), 페르소나 검사 결과는 [docs/persona_review.md](docs/persona_review.md)에 있습니다.

## 원본 자료

갈래 구성은 Codeflare 「Python Libraries · Ultimate Cheat Sheet」(표지 + 50쪽 중 49쪽)를 참고했고, 설명·예제·그림은 새로 만들었습니다. 원본을 그대로 따라 할 때 걸리는 곳(정오표)은 페이지 처음 화면과 부록 도감에 적었습니다.

---
글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표

연구실 캐릭터(박사·하루·초파리 연구원·주판봇·시아·모아·미공개 X1~X3)의 이름·설정·그림 저작권은 안상선에게 있으며 허락 없이 쓸 수 없습니다.

---

<a id="en"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="ja"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="uz"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="ru"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="vi"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="en"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="ja"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="uz"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="ru"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="vi"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="en"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="ja"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="uz"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="ru"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="vi"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="en"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="ja"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="uz"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="ru"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="vi"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="en"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="ja"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="uz"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="ru"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="vi"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="en"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="ja"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="uz"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="ru"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="vi"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.

---

<a id="en"></a>

# A Python library course you learn by doing

**Haru, Moa, and Sia's library class — 9 parts · 42 chapters · 3 exams · 251 appendix entries**

This is a lab commentary page for people learning programming for the first time. Unlisted students X1, X2, and X3 learn from Haru (Act 1), Moa (Act 2), and Sia (Act 3), and take exams from the Fruit Fly Researcher (pop quiz), AbaBot (practical exam), and the Doctor (final exam).

What each chapter contains

- **Role diagram**: plays in three steps — input → library → output
- **Colab code**: copy and paste into a new cell to run without any files
- **Actual run results**: the output and graphs on the page are values from actually running the code
- **Generative AI prompts**: for writing code · for reading results
- **Trap cards** and **explanations of the Python syntax used in this code**

Each part has a role map, an AI judgment corner (spotting what's wrong in code an AI gave you), a check quiz, and a Colab notebook. The final chapter is the [practice space](practice/index.en.html).

- Act 1 · Haru: Part 1 Tools you can use right away without installing · Part 2 Organizing text and records · Part 3 How to bring in a library
- Act 2 · Moa: Part 4 Numbers and tables · Part 5 Seeing things as graphs · Part 6 Web, files, and databases
- Act 3 · Sia: Part 7 Having machines learn · Part 8 Handling text, pictures, and sound · Part 9 Building and exporting

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated-edition address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Open with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. After 1–2 minutes it opens at `https://adminmrobo.github.io/python_library_lab/`. The notebooks are `notebooks/partN.ipynb`, and you can open them directly with the 「Open in Colab」 button on each page.

## Editing and rebuilding

Each chapter is one file, `build/cards/NNN_<id>.py` (explanation, code, role diagram, lines, prompts). Parts and exams are in `build/parts.py`, and the appendix atlas is in `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Image requests are in [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), and the persona review results are in [docs/persona_review.md](docs/persona_review.md).

## Source material

The topic structure refers to the Codeflare "Python Libraries · Ultimate Cheat Sheet" (cover + 49 of 50 pages); the explanations, examples, and diagrams were newly created. Places where following the original step by step gets stuck (errata) are noted on the page's opening screen and in the appendix atlas.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html), CEO, M-Robo Inc.

The names, settings, and artwork of the lab characters (the Doctor, Haru, the Fruit Fly Researcher, AbaBot, Sia, Moa, and unlisted X1–X3) belong to Ahn Sangsun and may not be used without permission.

---

<a id="zh"></a>

# 边学边练的 Python 库

**Haru、Moa、Sia 的库课程 — 9 部 · 42 章 · 第 3 次测验 · 附录图鉴 251 个**

这是为初学编程者准备的实验室讲解页面。未公开的学员 X1、X2、X3 向 Haru（第一幕）、Moa（第二幕）、Sia（第三幕）学习，并接受果蝇研究员（小测验）、算盘宝（实操测验）和博士（毕业测验）的考试。

每章包含的内容

- **作用图**：按"放入 → 库 → 输出"三步播放
- **Colab 代码**：复制后粘贴到新单元格即可运行，无需文件
- **实际运行结果**：页面上的输出和图都是实际运行代码得到的值
- **生成式 AI 提示词**：用于生成代码 · 用于解读结果
- **陷阱卡片**和**本代码中出现的 Python 语法**解释

每部都有角色地图、AI 判断角（找出 AI 所给代码中的问题）、确认测验和 Colab 笔记本，最后一章是[实战练习场](practice/index.zh.html)。

- 第一幕 · Haru：第 1 部 无需安装即可使用的工具 · 第 2 部 整理文字和记录 · 第 3 部 如何导入库
- 第二幕 · Moa：第 4 部 数字和表格 · 第 5 部 用图表呈现 · 第 6 部 网页、文件和数据库
- 第三幕 · Sia：第 7 部 让机器学习 · 第 8 部 处理文字、图像和声音 · 第 9 部 制作并输出

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。通过翻译版地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 用 GitHub Pages 打开

Settings → Pages → Source: *Deploy from a branch*，Branch: `main` / `(root)` → Save。1～2 分钟后即可在 `https://adminmrobo.github.io/python_library_lab/` 打开。笔记本位于 `notebooks/partN.ipynb`，也可通过页面上的「在 Colab 中打开」按钮直接打开。

## 修改并重新生成

每一章都是一个 `build/cards/NNN_<id>.py` 文件（说明、代码、作用图、台词、提示词）。部和测验在 `build/parts.py`，附录图鉴在 `build/atlas.py`。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

图片请求见 [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)，人物审查结果见 [docs/persona_review.md](docs/persona_review.md)。

## 原始资料

分类结构参考了 Codeflare 的「Python Libraries · Ultimate Cheat Sheet」（封面 + 50 页中的 49 页），说明、示例和图是重新制作的。对于照原版操作时会遇到的问题（勘误），已记录在页面开头和附录图鉴中。

---
文字 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

实验室角色（博士、Haru、果蝇研究员、算盘宝、Sia、Moa、未公开的 X1～X3）的名字、设定和插图版权归 Ahn Sangsun 所有，未经许可不得使用。

---

<a id="ja"></a>

# 実践で学ぶPythonライブラリ

**はるとモアとシアのライブラリ授業 — 9部 · 42章 · 試験3回 · 付録図鑑251個**

プログラミングを初めて学ぶ方のための研究室の解説ページです。未公開の受講生X1・X2・X3が、はる（第1幕）、モア（第2幕）、シア（第3幕）に学び、ショウジョウバエ研究員（小テスト）、アバボット（実技試験）、博士（卒業試験）に試験を受けます。

各章に入っているもの

- **役割の図**: 入れるもの → ライブラリ → 出てくるもの の3段階で再生
- **Colabのコード**: コピーして新しいセルに貼れば、ファイルなしで実行できます
- **実際の実行結果**: ページの出力と図はすべて、コードを実際に動かした値です
- **生成AIのプロンプト**: コード作成用・結果の読み方用
- **罠カード**と**このコードに出てくるPython文法**の解説

各部には役割マップ、AIの判断コーナー（AIが出したコードの変な点を探す）、確認クイズ、Colabノートブックがあり、最後の章は[実戦練習場](practice/index.ja.html)です。

- 第1幕・はる: 第1部 インストールなしですぐ使えるツール · 第2部 文字と記録を整理する · 第3部 ライブラリを取り込む方法
- 第2幕・モア: 第4部 数字と表 · 第5部 グラフで見る · 第6部 Webとファイルとデータベース
- 第3幕・シア: 第7部 機械に学ばせる · 第8部 文字・絵・音を扱う · 第9部 作って書き出す

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pagesで開く

Settings → Pages → Source: *Deploy from a branch*、Branch: `main` / `(root)` → Save。1〜2分後に `https://adminmrobo.github.io/python_library_lab/` で開けます。ノートブックは `notebooks/partN.ipynb` で、ページの「Colabで開く」ボタンからすぐ開けます。

## 直して再生成する

章は1つにつき `build/cards/NNN_<id>.py` ファイル1つです（説明、コード、役割の図、セリフ、プロンプト）。部・試験は `build/parts.py`、付録図鑑は `build/atlas.py` にあります。

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

絵の依頼は [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md)、ペルソナ検査の結果は [docs/persona_review.md](docs/persona_review.md) にあります。

## 原本資料

分野の構成はCodeflare「Python Libraries · Ultimate Cheat Sheet」（表紙＋50ページ中49ページ）を参考にしましたが、説明・例・図は新しく作りました。原本をそのまま真似するときにつまずく箇所（正誤表）は、ページの最初の画面と付録図鑑に書いています。

---
文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

研究室のキャラクター（博士・はる・ショウジョウバエ研究員・アバボット・シア・モア・未公開X1〜X3）の名前・設定・絵の著作権は Ahn Sangsun にあり、許可なく使用できません。

---

<a id="uz"></a>

# Ko‘rib-o‘rganib boradigan Python kutubxonalari

**Haru, Moa va Sia bilan kutubxona darsi — 9 qism · 42 bob · 3-imtihon · 251 ta ilova**

Python dasturlashni endi boshlaganlar uchun laboratoriya sharhi sahifasi. Noma’lum talaba X1·X2·X3 Haru (1-parda), Moa (2-parda), Sia (3-parda) dan o‘rganadi, va meva pashshasi tadqiqotchisi (kichik test), AbaBot (amaliy imtihon), Doktor (yakuniy imtihon) tomonidan imtihon oladi.

Har bobda nima bor

- **Rol rasmi**: kiradi → kutubxona → chiqadi, 3 bosqichda ijro etiladi
- **Colab kodi**: nusxalab yangi katakchaga qo‘ying, fayl kerak emas
- **Haqiqiy ijro natijasi**: sahifadagi chiqish va rasmlar kodni haqiqatan ishga tushirgan qiymatlar
- **Generativ AI so‘rovi**: kod yozish uchun · natijani o‘qish uchun
- **Tuzoq kartasi** va **bu kodda uchragan Python grammatikasi** izohi

Har qismda rol xaritasi, AI hukm burchagi (AI bergan koddagi g‘alati joyni topish), tekshiruv testi va Colab daftari bor. Oxirgi bob — [amaliy mashq maydoni](practice/index.uz.html).

- 1-parda · Haru: 1-qism o‘rnatishsiz darhol ishlatiladigan vositalar · 2-qism matn va yozuvlarni tartiblash · 3-qism kutubxonani chaqirish usuli
- 2-parda · Moa: 4-qism sonlar va jadvallar · 5-qism grafik bilan ko‘rsatish · 6-qism veb, fayl va ma’lumotlar bazasi
- 3-parda · Sia: 7-qism mashinaga o‘rgatish · 8-qism matn, rasm va ovozni qayta ishlash · 9-qism yasash va chiqarish

## Til

Bu seriya koreyscha asl nusxasi va 6 ta chet tilidagi nusxasida ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash qutisi yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi nusxaga o‘tadi. Tarjima manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## GitHub Pages orqali ochish

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. 1–2 daqiqadan so‘ng `https://adminmrobo.github.io/python_library_lab/` manzilida ochiladi. Daftar `notebooks/partN.ipynb`, sahifadagi «Colab’da ochish» tugmasi bilan darhol ochiladi.

## Tahrirlash va qayta yasash

Har bir bob `build/cards/NNN_<id>.py` fayli (izoh, kod, rol rasmi, replika, so‘rov). Qismlar va imtihonlar `build/parts.py`, ilovalar `build/atlas.py` da.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Rasm so‘rovi [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md) da, persona tekshiruvi natijasi [docs/persona_review.md](docs/persona_review.md) da.

## Manba materiali

Bo‘limlar tuzilishi Codeflare «Python Libraries · Ultimate Cheat Sheet» (muqova + 50 sahifadan 49 tasi) dan olindi, izohlar, misollar va rasmlar yangidan yaratildi. Asl manbani aynan takrorlaganda qiyinchilik tug‘diradigan joylar (xatolar ro‘yxati) sahifa boshida va ilovalar katalogida yozilgan.

---
Muallif: Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Laboratoriya qahramonlarining (Doktor, Haru, meva pashshasi tadqiqotchisi, AbaBot, Sia, Moa, noma’lum X1–X3) nomlari, sozlamalari va rasmlari mualliflik huquqi Ahn Sangsunga tegishli, ruxsatsiz foydalanish mumkin emas.

---

<a id="ru"></a>

# Python-библиотеки, которые изучаются на практике

**Уроки библиотек Ха-ру, Мoa и Ся — часть 9 · глава 42 · экзамен 3 · справочник приложения 251 шт.**

Страница-разбор для тех, кто только начинает программировать. Ученик X1, X2, X3 (без раскрытия имён) учится у Ха-ру (акт 1), Моа (акт 2) и Ся (акт 3), а экзамены сдаёт у Исследователя-дрозофилы (мини-тест), АбаБота (практический экзамен) и Доктора (итоговый экзамен).

Что есть в каждой главе

- **Схема роли**: показывает путь «что кладём → библиотека → что получаем» в 3 шага
- **Код для Colab**: скопируйте и вставьте в новую ячейку — запускается без файлов
- **Реальные результаты запуска**: вывод и графики на странице получены от реального запуска кода
- **Промпты для генеративного ИИ**: для написания кода · для объяснения результатов
- **Карточки с ловушками** и разбор **синтаксиса Python из этого кода**

В каждой части есть карта ролей, раздел «Оценка ИИ» (поиск странностей в коде от ИИ), вопросы для проверки и блокнот Colab, а последняя глава — [тренажёр](practice/index.ru.html).

- Акт 1 · Ха-ру: часть 1 — инструменты, которыми можно пользоваться сразу без установки · часть 2 — обработка текста и записей · часть 3 — как подключать библиотеки
- Акт 2 · Моа: часть 4 — числа и таблицы · часть 5 — наглядность через графики · часть 6 — веб, файлы и базы данных
- Акт 3 · Ся: часть 7 — учим машину учиться · часть 8 — работа с текстом, изображениями и звуком · часть 9 — создание и экспорт результатов

## Язык

Этот цикл доступен на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню страницы — список 🌐 Язык, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Открыть через GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Через 1–2 минуты страница откроется по адресу `https://adminmrobo.github.io/python_library_lab/`. Блокноты — `notebooks/partN.ipynb`, открыть их можно кнопкой «Открыть в Colab» на странице.

## Правка и пересборка

Одна глава — это один файл `build/cards/NNN_<id>.py` (описание, код, схема роли, реплики, промпт). Части и экзамены — в `build/parts.py`, справочник приложения — в `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Запросы на изображения — в [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), результаты проверки персонажей — в [docs/persona_review.md](docs/persona_review.md).

## Исходные материалы

Структура разделов опиралась на Codeflare «Python Libraries · Ultimate Cheat Sheet» (обложка + 49 из 50 страниц), а объяснения, примеры и рисунки созданы заново. Места, где при следовании оригиналу возникают трудности (исправления), указаны в начале страницы и в справочнике приложения.

---
Текст · Ан Сангсон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Имена, настройки и авторские права на изображения персонажей лаборатории (Доктор, Ха-ру, Исследователь-дрозофила, АбаБот, Ся, Моа, ученики X1–X3, без раскрытия имён) принадлежат Ан Сангсону и не могут использоваться без разрешения.

---

<a id="vi"></a>

# Thư viện Python qua thực hành

**Lớp học thư viện của Hạ, Moa và Sia — 9 phần · 42 chương · 3 bài kiểm tra · 251 mục trong phụ lục**

Đây là trang giải thích của phòng thí nghiệm dành cho người mới học lập trình. Học viên ẩn danh X1, X2, X3 học cùng Hạ (hồi 1), Moa (hồi 2) và Sia (hồi 3), và làm bài kiểm tra với Nhà nghiên cứu Ruồi giấm (kiểm tra ngắn), AbaBot (kiểm tra thực hành) và Tiến sĩ (kiểm tra tốt nghiệp).

Mỗi chương có gì

- **Sơ đồ vai trò**: chạy ba bước đưa vào → thư viện → đưa ra
- **Code Colab**: sao chép và dán vào ô mới để chạy mà không cần file
- **Kết quả chạy thật**: đầu ra và hình trên trang đều là giá trị có được khi chạy code thật
- **Prompt cho AI tạo sinh**: để viết code · để đọc kết quả
- **Thẻ cạm bẫy** và **giải thích cú pháp Python** có trong code

Mỗi phần có bản đồ vai trò, mục phán đoán AI (tìm điểm kỳ lạ trong code AI đưa ra), câu đố kiểm tra và sổ tay Colab. Chương cuối là [bài tập thực hành](practice/index.vi.html).

- Hồi 1 · Hạ: Phần 1 công cụ dùng ngay không cần cài đặt · Phần 2 sắp xếp chữ và bản ghi · Phần 3 cách nhập thư viện
- Hồi 2 · Moa: Phần 4 số và bảng · Phần 5 xem bằng biểu đồ · Phần 6 web, file và cơ sở dữ liệu
- Hồi 3 · Sia: Phần 7 để máy học · Phần 8 xử lý chữ, hình và âm thanh · Phần 9 làm ra và xuất ra

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và sáu bản ngôn ngữ nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/python_library_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Mở bằng GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, Branch: `main` / `(root)` → Save. Sau 1–2 phút sẽ mở được tại `https://adminmrobo.github.io/python_library_lab/`. Sổ tay là `notebooks/partN.ipynb`, và có thể mở trực tiếp bằng nút 「Mở trong Colab」 trên trang.

## Sửa và build lại

Mỗi chương là một file `build/cards/NNN_<id>.py` (giải thích, code, sơ đồ vai trò, lời thoại, prompt). Phần và bài kiểm tra ở `build/parts.py`, phụ lục ở `build/atlas.py`.

```bash
pip install numpy pandas matplotlib seaborn scipy sympy polars plotly kaleido requests beautifulsoup4 \
  openpyxl scikit-learn xgboost torch nltk pillow opencv-python-headless tokenizers soundfile \
  fastapi httpx pydantic schedule pytest streamlit
python build/build.py              # 모든 장 실행 → index.html, assets/img, notebooks
python build/build.py numpy re     # 몇 장만 시험 (build/_preview/<id>.json)
python build/make_kg.py            # 지식 색인 꼬리표 다시 만들기 (빌드 끝에 자동으로 덧붙음)
```

Yêu cầu hình vẽ có trong [IMAGE_PROMPTS.md](IMAGE_PROMPTS.md), kết quả rà soát nhân vật trong [docs/persona_review.md](docs/persona_review.md).

## Tài liệu gốc

Cấu trúc các nhánh tham khảo từ Codeflare 「Python Libraries · Ultimate Cheat Sheet」 (bìa + 49/50 trang), còn phần giải thích, ví dụ và hình vẽ được làm mới. Những chỗ dễ vấp khi làm theo bản gốc (đính chính) được ghi ở đầu trang và trong phụ lục.

---
Viết bởi Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

Tên, thiết lập và bản quyền hình vẽ của các nhân vật phòng thí nghiệm (Tiến sĩ, Hạ, Nhà nghiên cứu Ruồi giấm, AbaBot, Sia, Moa, học viên ẩn danh X1–X3) thuộc về Ahn Sangsun và không được dùng khi chưa có sự cho phép.
