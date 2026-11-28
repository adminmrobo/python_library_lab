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
