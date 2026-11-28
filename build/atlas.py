# -*- coding: utf-8 -*-
"""부록 도감: 원본 치트시트(50쪽 중 49쪽 확보)에 나온 라이브러리를 갈래별로 다시 정리했다.

설명 문장은 원본을 옮기지 않고 새로 썼다. note는 원본과 다른 점·주의점(정오표)이다.
pip: "표준"이면 파이썬에 들어 있음, 아니면 pip로 설치할 꾸러미 이름.
card: 본문 카드 id가 있으면 바로 가기.
"""

GROUPS = ["표준 라이브러리", "웹·데이터베이스", "데이터 과학", "AI·머신러닝", "자동화·문서·보안", "배포·클라우드·개발 도구"]

# (id, 이름, 갈래, 원본 쪽)
CATS = [
    ("sys", "시스템·운영체제", 0, 1), ("file", "파일·폴더", 0, 2), ("math", "수학·통계(기본)", 0, 3),
    ("time", "날짜·시간", 0, 4), ("ds", "자료구조", 0, 5), ("func", "함수형 도구", 0, 6),
    ("text", "글자 처리", 0, 7), ("ser", "데이터 직렬화", 0, 8), ("conc", "동시·병렬 실행", 0, 9),
    ("dev", "개발 도우미", 0, 10),
    ("web", "웹 프레임워크", 1, 11), ("aweb", "비동기 웹", 1, 12), ("scrape", "웹 스크래핑", 1, 14),
    ("rdb", "관계형 데이터베이스", 1, 16), ("nosql", "NoSQL·검색 DB", 1, 17), ("orm", "ORM·마이그레이션", 1, 18),
    ("net", "네트워크·통신", 1, 19), ("api", "API·검증", 1, 20),
    ("num", "수치 계산", 2, 21), ("df", "데이터 분석(표)", 2, 22), ("stat", "통계 분석", 2, 23),
    ("viz", "시각화", 2, 24), ("dash", "대시보드", 2, 25), ("big", "빅데이터", 2, 26),
    ("fin", "금융 데이터", 2, 27), ("geo", "지리 공간", 2, 28),
    ("ml", "머신러닝", 3, 29), ("dl", "딥러닝", 3, 30), ("nlp", "자연어 처리", 3, 31),
    ("llm", "대규모 언어 모델", 3, 32), ("agent", "AI 에이전트·생성 AI", 3, 33), ("cv", "컴퓨터 비전", 3, 34),
    ("audio", "소리·음성", 3, 35), ("mlops", "모델 배포·MLOps", 3, 36),
    ("browser", "브라우저 자동화", 4, 15), ("auto", "데스크톱·작업 자동화", 4, 37), ("crypto", "보안·암호", 4, 38),
    ("netsec", "네트워크 방어", 4, 39), ("pdf", "PDF·문서", 4, 40), ("excel", "엑셀·스프레드시트", 4, 41),
    ("gui", "데스크톱 화면(GUI)", 4, 42), ("game", "게임·3D", 4, 43), ("media", "이미지·영상·멀티미디어", 4, 44),
    ("cloud", "클라우드", 5, 45), ("devops", "데브옵스·인프라", 5, 46), ("test", "테스트·품질", 5, 47),
    ("debug", "디버깅·성능", 5, 48), ("cli", "CLI·패키징·코드 품질", 5, 49), ("eco", "설치·환경 관리", 5, 50),
]

S = "표준"
_RAW = """
sys|os|운영체제와 대화한다: 현재 폴더, 환경 변수, 파일 목록|표준
sys|sys|실행 중인 파이썬 정보와 인자, 종료를 다룬다|표준|card=sys
sys|platform|운영체제 이름과 파이썬 버전을 알려 준다|표준|card=sys
sys|subprocess|다른 프로그램·명령을 실행하고 결과를 받는다|표준
sys|shutil|파일 복사·이동·폴더 통째 삭제, 디스크 여유 공간 확인|표준
file|pathlib|파일·폴더 경로를 / 로 잇고 존재 여부를 확인한다|표준|card=pathlib
file|glob|*.csv 같은 모양으로 파일을 한꺼번에 찾는다|표준
file|fnmatch|파일 이름이 모양(*.txt)에 맞는지 검사한다|표준
file|fileinput|여러 파일을 한 줄씩 이어서 읽는다|표준
file|tempfile|쓰고 버릴 임시 파일·폴더를 만든다|표준
math|math|제곱근·원주율·올림 등 실수 계산|표준|card=math
math|cmath|복소수 계산 (√-1 = 1j)|표준
math|statistics|평균·중앙값·표준편차|표준|card=statistics
math|decimal|0.1+0.2가 정확히 0.3이 되는 십진 계산 (돈 계산)|표준
math|fractions|1/3을 분수 그대로 다룬다|표준
time|datetime|날짜·시각 만들기, 더하고 빼기|표준|card=datetime
time|zoneinfo|서울·뉴욕 같은 시간대 변환 (3.9+)|표준
time|time|걸린 시간 재기, 잠시 멈추기|표준
time|sched|프로그램 안에서 일을 예약 실행|표준
time|calendar|달력 출력, 윤년 확인|표준
ds|collections|Counter(개수 세기)·defaultdict·deque 등 특수 상자|표준|card=collections
ds|array|같은 자료형 숫자를 촘촘히 담는 배열|표준
ds|heapq|가장 작은 값 몇 개를 빠르게 꺼낸다|표준
ds|queue|여러 일꾼이 안전하게 나눠 쓰는 대기열|표준
ds|bisect|정렬된 목록에서 넣을 자리를 찾는다|표준
func|itertools|조합·순열·모든 짝 만들기|표준|card=itertools
func|functools|함수에 인자 미리 채우기(partial), 결과 기억(cache)|표준
func|operator|+ - 같은 연산을 함수로 쓴다|표준
func|contextlib|with 문에 쓸 도구를 쉽게 만든다|표준
func|copy|겹겹이 든 자료를 통째로 복사(deepcopy)|표준
text|re|정규표현식으로 글자 모양 찾기·바꾸기|표준|card=re
text|string|알파벳·숫자 같은 글자 모음 상수|표준
text|textwrap|긴 글을 정해진 폭으로 줄바꿈|표준
text|difflib|두 글이 얼마나 비슷한지·어디가 다른지|표준
text|unicodedata|é처럼 조합된 글자를 한 모양으로 맞춘다(정규화)|표준|note=원본 예시의 결합 문자가 흐릿하게 찍혀 있어요. 'é'가 나오려면 'e\\u0301'이어야 하고, '\\u0300'이면 'è'가 됩니다.
ser|json|사전·목록 ↔ JSON 글자|표준|card=json
ser|csv|쉼표로 나눈 표 파일 읽고 쓰기|표준|card=csv
ser|pickle|파이썬 물건을 통째로 파일에 저장|표준|note=남이 준 pickle 파일은 절대 열지 마세요(열 때 코드가 실행될 수 있음). 원본 출력 예시는 줄인 표기로, 실제 결과는 e.로 끝나요.
ser|struct|숫자를 바이트로 꾸리고 푼다|표준
ser|tomllib|설정 파일(TOML) 읽기 (3.11+)|표준
conc|threading|여러 일을 번갈아 동시에(스레드)|표준
conc|multiprocessing|CPU 여러 개로 진짜 동시에|표준
conc|asyncio|기다리는 일이 많을 때 비동기 실행|표준
conc|concurrent.futures|일꾼 묶음(pool)에 일을 나눠 맡긴다|표준
conc|contextvars|비동기 작업마다 따로 기억하는 값|표준
dev|argparse|명령줄 옵션(--name 같은) 읽기|표준
dev|logging|실행 기록(로그) 남기기|표준
dev|warnings|경고 메시지 내기·끄기|표준
dev|inspect|함수의 인자 모양 들여다보기|표준
dev|dataclasses|자료 묶음 클래스를 짧게 만들기|표준
dev|typing|자료형 힌트(Optional[int] 등)|표준
web|Django|로그인·관리자 화면까지 다 갖춘 웹 프레임워크|django
web|Flask|가볍게 시작하는 웹 프레임워크|flask
web|FastAPI|자료형 검사가 자동인 빠른 API 프레임워크|fastapi|card=fastapi
web|Bottle|파일 하나로 된 아주 작은 웹 프레임워크|bottle
web|Pyramid|설정을 세밀하게 고르는 웹 프레임워크|pyramid
aweb|Starlette|가벼운 비동기(ASGI) 웹 바탕 (FastAPI의 기반)|starlette
aweb|Tornado|오래 연결을 유지하는 비동기 웹 서버|tornado
aweb|Litestar|자료형 중심 비동기 웹 프레임워크|litestar
aweb|Sanic|빠른 비동기 웹 서버|sanic
aweb|Quart|Flask와 같은 모양의 비동기 프레임워크|quart
aweb|uvicorn|ASGI 앱을 실제로 켜 주는 서버|uvicorn
scrape|Beautiful Soup|HTML에서 필요한 태그 글자 골라내기|beautifulsoup4|card=bs4
scrape|lxml|빠른 HTML·XML 해석기|lxml
scrape|selectolax|아주 빠른 HTML 해석기|selectolax
scrape|Scrapy|여러 쪽을 따라가며 수집하는 크롤링 틀|scrapy
scrape|Parsel|CSS·XPath로 HTML 고르기|parsel
browser|Selenium|진짜 브라우저를 코드로 조작|selenium
browser|Playwright|여러 브라우저 자동 조작·시험|playwright|note=pip 설치 뒤 playwright install 로 브라우저를 따로 내려받아야 해요.
browser|MechanicalSoup|간단한 웹 양식 자동 입력|MechanicalSoup
browser|Splinter|브라우저 시험을 쉽게 쓰는 포장|splinter
browser|DrissionPage|크로미움 브라우저 조작|DrissionPage
rdb|sqlite3|파일 하나짜리 데이터베이스|표준|card=sqlite3
rdb|SQLAlchemy|여러 데이터베이스를 같은 모양으로 다루기|sqlalchemy
rdb|psycopg|PostgreSQL 연결|psycopg[binary]
rdb|PyMySQL|MySQL·MariaDB 연결 (순수 파이썬)|pymysql
rdb|MySQL Connector|MySQL 공식 연결 도구|mysql-connector-python
nosql|PyMongo|MongoDB 연결|pymongo
nosql|redis|Redis(빠른 메모리 저장소) 연결|redis
nosql|TinyDB|JSON 파일 하나짜리 작은 DB|tinydb
nosql|Elasticsearch|검색 엔진 색인 다루기|elasticsearch
nosql|Cassandra Driver|Cassandra 분산 DB 연결|cassandra-driver
orm|Django ORM|장고 안에서 표를 클래스로 다루기|django
orm|Peewee|작고 쉬운 ORM|peewee
orm|Tortoise ORM|비동기 ORM|tortoise-orm|note=최근 버전은 IntField(pk=True) 대신 primary_key=True를 씁니다(pk는 경고 후 사라질 예정).
orm|SQLModel|Pydantic + SQLAlchemy를 합친 ORM|sqlmodel
orm|Alembic|데이터베이스 표 구조 바꾸기(마이그레이션)|alembic
net|socket|네트워크 연결의 가장 밑바닥|표준
net|ssl|암호화 연결(TLS) 설정|표준
net|websockets|실시간 양방향 연결|websockets
net|Paramiko|SSH로 원격 서버 접속|paramiko
net|Twisted|이벤트 기반 네트워크 틀|twisted
api|Pydantic|데이터 모양 검사·변환|pydantic|card=pydantic
api|Marshmallow|데이터 직렬화·검사|marshmallow
api|Graphene|GraphQL API 만들기|graphene
api|Strawberry|자료형 힌트로 GraphQL 만들기|strawberry-graphql
api|grpcio|gRPC 원격 호출|grpcio
num|NumPy|숫자 배열을 한 번에 계산|numpy|card=numpy
num|SciPy|통계 검정·적분·최적화|scipy|card=scipy
num|SymPy|문자식 그대로 풀기|sympy|card=sympy
num|mpmath|원하는 자릿수만큼 정밀 계산|mpmath
num|Numba|숫자 함수를 기계어로 바꿔 빠르게|numba
df|pandas|열 이름 있는 표 다루기|pandas|card=pandas
df|Polars|빠른 표 도구|polars|card=polars
df|Dask|메모리보다 큰 표를 나눠 처리|dask[dataframe]|note=zsh에서는 대괄호 때문에 "dask[dataframe]"처럼 따옴표로 감싸야 해요.
df|Modin|pandas 코드를 여러 CPU로|modin[ray]
df|PyArrow|열 중심 데이터 형식(Arrow·Parquet)|pyarrow
stat|statsmodels|회귀분석 결과표·통계 모형|statsmodels
stat|PyMC|베이지안 모형 정의·추정|pymc
stat|ArviZ|베이지안 추정 결과 살펴보기|arviz
stat|Pingouin|t-검정 등 통계 검정을 한 줄로|pingouin
stat|Lifelines|생존 분석(이탈까지 걸린 시간)|lifelines
viz|matplotlib|파이썬 그래프의 기본|matplotlib|card=matplotlib
viz|seaborn|통계 그림을 짧게|seaborn|card=seaborn
viz|Plotly|마우스로 살펴보는 그림|plotly|card=plotly
viz|Bokeh|웹용 대화형 그림|bokeh
viz|Altair|문법처럼 선언하는 그림|altair
dash|Streamlit|파이썬 몇 줄로 웹 화면|streamlit|card=streamlit
dash|Dash|Plotly 기반 대시보드|dash
dash|Panel|노트북·웹 대시보드|panel
dash|Gradio|AI 모델 시연 화면|gradio
dash|Voilà|노트북을 대시보드로 띄우기|voila
big|PySpark|여러 컴퓨터에 나눠 처리(Spark)|pyspark
big|Ray|분산 실행 틀|ray
big|DuckDB|파일 하나로 빠른 분석 SQL|duckdb
big|Vaex|큰 표를 메모리 아껴 분석|vaex|note=최근 몇 년 업데이트가 거의 없어요. 새 프로젝트라면 Polars·DuckDB를 먼저 보세요.
big|Ibis|같은 코드로 여러 DB 엔진에 질의|ibis-framework
fin|yfinance|시세 내려받기 (비공식)|yfinance
fin|vectorbt|매매 전략 지표 계산|vectorbt
fin|pandas-datareader|경제 통계 내려받기|pandas-datareader|note=관리가 사실상 멈춰 최신 파이썬에서 오류가 나는 사례가 많아요. 참고용으로만 보세요.
fin|QuantLib|채권·파생상품 계산|QuantLib
fin|empyrical-reloaded|누적 수익률 등 성과 지표|empyrical-reloaded|note=설치 이름과 달리 import empyrical로 불러와요.
geo|GeoPandas|지도 데이터를 표처럼|geopandas
geo|Shapely|점·선·면 도형 계산|shapely
geo|Folium|웹 지도 만들기|folium
geo|Rasterio|위성 사진 같은 격자 지도 읽기|rasterio
geo|PyProj|좌표계 변환|pyproj
ml|scikit-learn|머신러닝 기본 도구 모음|scikit-learn|card=sklearn_reg
ml|XGBoost|부스팅 나무 모델|xgboost|card=xgboost
ml|LightGBM|빠른 부스팅 나무 모델|lightgbm
ml|CatBoost|범주형 열에 강한 부스팅|catboost
ml|Optuna|하이퍼파라미터 자동 탐색|optuna
dl|PyTorch|텐서·자동 미분·신경망|torch|card=torch
dl|TensorFlow|구글의 딥러닝 틀|tensorflow
dl|Keras|신경망 층을 쌓는 쉬운 틀|keras|note=Keras 3은 pip install keras만으로는 돌지 않아요. TensorFlow·JAX·PyTorch 중 하나를 백엔드로 함께 설치합니다.
dl|JAX|미분 가능한 NumPy|jax
dl|Flax|JAX용 신경망 층|flax|note=예전 flax.linen도 동작하지만, 지금 공식 문서는 새 API flax.nnx를 먼저 권해요.
nlp|NLTK|문장 자르기·단어 빈도|nltk|card=nltk|note=word_tokenize는 처음에 nltk.download로 데이터를 받아야 해요. wordpunct_tokenize는 바로 됩니다.
nlp|spaCy|빠른 자연어 처리 파이프라인|spacy
nlp|Gensim|토픽 모델·단어 사전|gensim
nlp|TextBlob|간단한 감성 분석(영어)|textblob
nlp|Stanza|여러 언어 NLP 파이프라인|stanza
llm|Transformers|공개 AI 모델 불러오기|transformers
llm|Tokenizers|AI 모델용 글자 자르기|tokenizers|card=tokenizers
llm|Sentence Transformers|문장을 숫자 벡터로(임베딩)|sentence-transformers
llm|PEFT|LoRA 등 가벼운 추가 학습|peft
llm|Accelerate|여러 GPU 학습 설정|accelerate
agent|LangChain|AI 에이전트 작업 흐름|langchain
agent|LlamaIndex|문서 검색(RAG)용 색인|llama-index
agent|OpenAI SDK|OpenAI API 호출|openai|note=API 키는 코드에 쓰지 말고 환경 변수로 둡니다.
agent|CrewAI|역할 나눈 여러 에이전트|crewai
agent|LangGraph|상태가 있는 에이전트 흐름|langgraph
cv|OpenCV|윤곽선·물체 찾기|opencv-python|card=opencv
cv|Pillow|그림 열기·크기·색 바꾸기|Pillow|card=pillow
cv|scikit-image|그림 처리 알고리즘 모음|scikit-image
cv|MediaPipe|손·얼굴 인식 모델|mediapipe
cv|Ultralytics|YOLO 물체 탐지|ultralytics
audio|librosa|소리 특징 분석|librosa
audio|SoundFile|소리 파일 ↔ 숫자 배열|soundfile|card=soundfile
audio|SpeechRecognition|음성 인식 서비스 연결|SpeechRecognition
audio|torchaudio|PyTorch용 소리 도구|torchaudio|note=최근 버전은 파일 읽기에 torchcodec을 따로 설치해야 할 수 있어요.
audio|Whisper|음성을 글자로 받아쓰기|openai-whisper|note=시스템에 FFmpeg가 있어야 해요.
mlops|MLflow|실험 기록·모델 관리|mlflow
mlops|ONNX Runtime|여러 틀의 모델을 빠르게 실행|onnxruntime
mlops|BentoML|모델을 서비스로 포장|bentoml
mlops|DVC|데이터 버전 관리|dvc
mlops|Weights & Biases|실험 기록 대시보드|wandb
auto|PyAutoGUI|마우스·키보드 자동 조작|pyautogui
auto|APScheduler|배경 예약 실행|APScheduler
auto|schedule|사람 말 같은 예약 실행|schedule|card=schedule
auto|watchdog|폴더 변화 감시|watchdog
auto|pynput|키보드·마우스 입력 읽기|pynput
crypto|cryptography|검증된 암호화 (Fernet 등)|cryptography
crypto|PyCryptodome|여러 암호 알고리즘|pycryptodome
crypto|hashlib|해시(지문) 만들기|표준
crypto|hmac|비밀 키로 메시지 인증|표준
crypto|secrets|안전한 무작위 토큰|표준
netsec|Scapy|패킷 만들고 살펴보기|scapy|note=허가받은 내 네트워크에서만 씁니다.
netsec|python-nmap|허가된 네트워크 점검(nmap 연결)|python-nmap|note=nmap 프로그램을 따로 설치해야 하고, 남의 네트워크를 허락 없이 점검하면 안 됩니다.
netsec|dpkt|패킷 구조 해석|dpkt
netsec|PyShark|저장된 캡처 파일 분석|pyshark
netsec|dnspython|DNS 조회|dnspython
pdf|pypdf|PDF 쪽 읽기·합치기|pypdf
pdf|PyMuPDF|PDF 살펴보기·글자 추출|pymupdf|note=AGPL 라이선스라 회사 제품에 넣을 때는 조건을 확인하세요. 요즘은 import pymupdf로 불러와요.
pdf|pdfplumber|PDF 표 뽑기|pdfplumber
pdf|python-docx|워드 문서 만들기|python-docx
pdf|ReportLab|PDF 새로 그리기|reportlab
excel|openpyxl|xlsx 만들기·읽기|openpyxl|card=openpyxl
excel|XlsxWriter|xlsx 쓰기 전용(서식·차트 강함)|XlsxWriter
excel|xlrd|옛 xls 읽기 전용|xlrd
excel|pyxlsb|바이너리 xlsb 읽기|pyxlsb
excel|odfpy|ODS(오픈오피스) 문서|odfpy
gui|tkinter|기본 데스크톱 창|표준
gui|PyQt6|Qt 기반 본격 데스크톱 앱|PyQt6
gui|PySide6|Qt 공식 파이썬 바인딩|PySide6
gui|Kivy|터치 화면 앱|kivy
gui|CustomTkinter|tkinter를 요즘 모양으로|customtkinter|note=원본 자료에는 설치·import 이름이 'customlcikten'·'cusmomltikton'으로 깨져 있어요. 바른 이름은 customtkinter입니다.
game|pygame|2D 게임 기본|pygame
game|Arcade|교육용 2D 게임 틀|arcade
game|Panda3D|3D 게임 엔진|panda3d
game|Ursina|쉬운 3D 게임|ursina
game|pyglet|창·소리·OpenGL|pyglet
media|MoviePy|영상 자르기·붙이기|moviepy|note=2.x부터 from moviepy import VideoFileClip (예전 moviepy.editor는 사라짐).
media|imageio|그림·영상 파일 읽고 쓰기|imageio
media|PyAV|FFmpeg 영상 스트림 직접 다루기|av
media|ffmpeg-python|FFmpeg 명령을 파이썬으로|ffmpeg-python|note=오랫동안 업데이트가 없어요.
media|Pydub|소리 자르기·붙이기|pydub|note=Python 3.13에서는 audioop-lts를 함께 설치해야 import가 됩니다.
cloud|boto3|AWS(S3 등) 다루기|boto3
cloud|Azure Blob|Azure 저장소|azure-storage-blob
cloud|Google Cloud Storage|구글 클라우드 저장소|google-cloud-storage
cloud|BigQuery|구글 데이터 웨어하우스 질의|google-cloud-bigquery
cloud|OCI|오라클 클라우드|oci
devops|Docker SDK|도커 엔진 조작|docker
devops|Kubernetes Client|쿠버네티스 API|kubernetes
devops|Ansible Runner|플레이북 실행|ansible-runner
devops|Pulumi|코드로 인프라 정의|pulumi|note=pulumi.export는 pulumi up으로 실행되는 프로그램 안에서만 동작해요.
devops|Fabric|SSH 원격 작업 자동화|fabric
test|unittest|표준 시험 틀|표준
test|pytest|짧게 쓰는 시험 틀|pytest|card=pytest
test|Hypothesis|시험 입력 자동 생성|hypothesis
test|coverage|시험이 코드를 얼마나 덮는지|coverage
test|tox|여러 환경에서 시험|tox
debug|pdb|한 줄씩 멈춰 보는 디버거|표준
debug|timeit|짧은 코드 실행 시간|표준
debug|cProfile|어디서 시간이 드는지|표준
debug|memory-profiler|줄마다 메모리 사용량|memory-profiler|note=원본 설명의 'decoated'는 'decorated'의 오타예요. 관리가 멈춘 도구라 Scalene을 먼저 권합니다.
debug|py-spy|실행 중인 프로그램 엿보기|py-spy
debug|Scalene|CPU·메모리를 함께 측정|scalene
cli|Click|명령줄 프로그램 만들기|click
cli|Typer|자료형 힌트로 CLI 만들기|typer
cli|Rich|터미널 출력 꾸미기|rich
cli|setuptools|꾸러미 만들기·찾기|setuptools
cli|Hatch|꾸러미 빌드·관리|hatch
cli|Ruff|아주 빠른 코드 검사기|ruff
cli|Black|코드 모양 자동 정리|black
cli|mypy|자료형 정적 검사|mypy
eco|pip|꾸러미 설치 관리자|함께 설치됨|card=pip|note=원본은 '외부 설치(Third-party)'로 분류했지만, pip는 파이썬과 함께 깔려요. pip install pip는 업그레이드(-U) 용도입니다.
eco|venv|가상환경 만들기|표준|card=venv
eco|uv|아주 빠른 설치·환경 관리|uv
eco|pipx|명령줄 도구를 따로 떨어진 환경에 설치|pipx
eco|Poetry|프로젝트 의존성 관리|poetry|note=프로젝트 환경에 pip로 넣기보다 pipx나 공식 설치 스크립트로 설치하길 권해요.
"""

ATLAS = []
for line in _RAW.strip().splitlines():
    parts = line.split("|")
    cat, name, role, pip = parts[:4]
    e = dict(cat=cat, name=name, role=role, pip=pip)
    for extra in parts[4:]:
        k, v = extra.split("=", 1)
        e[k] = v
    ATLAS.append(e)

CATS = [dict(id=c[0], name=c[1], group=GROUPS[c[2]], page=c[3]) for c in CATS]
_ids = {c["id"] for c in CATS}
assert all(e["cat"] in _ids for e in ATLAS), "도감 갈래 id 오류"
