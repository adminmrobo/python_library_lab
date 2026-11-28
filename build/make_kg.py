"""지식 색인(kg) 꼬리표를 카드·부 데이터에서 만든다. build.py가 끝난 뒤 kg/reapply.py가 페이지에 덧붙인다."""
import glob, json, os, sys, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
import parts as P
DATE = "2026-11-29"

def load(p):
    s = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

nodes, edges = [], []
def node(i, t, ko, en, anchor, d, dom):
    nodes.append(dict(id=i, type=t, label=dict(ko=ko, en=en), page="index", anchor=anchor, level=1 if t == "Topic" else 2,
                      status="known", confidence="high", coverage="explained", domain=dom, match=[], definition=dict(ko=d)))
for pt in P.PARTS:
    node(f"lab:topic/pylib-part{pt['n']}", "Topic", pt["title"], f"Python libraries part {pt['n']}", f"#p{pt['n']}", pt["lead"], ["data"])
for p in sorted(glob.glob(os.path.join(ROOT, "build", "cards", "*.py"))):
    c = load(p).CARD
    i = f"lab:method/pylib-{c['id'].replace('_','-')}"
    node(i, "Method", c["lib"], c["lib"], "#" + c["id"], c["role"], ["data", "ai"] if c["part"] >= 7 else ["data"])
    edges.append(dict(s=i, p="lab:broader", o=f"lab:topic/pylib-part{c['part']}", anchor="#" + c["id"], confidence="high"))
CON = [
    ("standard-library", "표준 라이브러리", "standard library", "#p1", "파이썬을 설치하면 함께 들어 있어 import만 하면 쓰는 라이브러리.", 1),
    ("virtual-environment", "가상환경", "virtual environment", "#venv", "프로젝트마다 라이브러리 버전을 따로 두는 파이썬 방.", 3),
    ("regular-expression", "정규표현식", "regular expression", "#re", "글자의 모양(패턴)을 기호로 적어 찾고 바꾸는 방법.", 2),
    ("train-test-split", "연습·시험 데이터 나누기", "train-test split", "#sklearn_split", "모델을 처음 보는 데이터로 채점하려고 데이터를 미리 나누는 일.", 7),
    ("overfitting", "과적합", "overfitting", "#sklearn_split", "연습 데이터는 잘 맞히지만 처음 보는 데이터에서는 점수가 떨어지는 상태.", 7),
    ("floating-point-error", "소수 표현 오차", "floating-point error", "#pytest", "0.1처럼 2진수로 정확히 못 나타내는 소수가 아주 조금 어긋나 저장되는 현상.", 9),
    ("api", "API", "API", "#fastapi", "프로그램끼리 정해진 주소로 요청하고 답을 주고받는 창구.", 9),
    ("token", "토큰", "token", "#tokenizers", "AI 언어 모델이 글을 자르는 조각 단위.", 8),
    ("ai-output-check", "AI 결과 확인 습관", "checking AI output", "#p3", "AI가 준 코드·숫자를 실행해 보고 가정과 철자를 확인하는 습관.", 3),
]
for k, ko, en, a, d, pn in CON:
    nodes.append(dict(id=f"lab:concept/{k}", type="Concept", label=dict(ko=ko, en=en), page="index", anchor=a, level=2, status="known",
                      confidence="high", coverage="explained", domain=["data"], match=[], definition=dict(ko=d)))
    edges.append(dict(s=f"lab:concept/{k}", p="lab:broader", o=f"lab:topic/pylib-part{pn}", anchor=a, confidence="high"))
kg = dict(version="1.0", page="index", nodes=nodes, edges=edges)
meta = dict(title="해 보면서 배우는 파이썬 라이브러리", number="01", series="해 보면서 배우는 파이썬 라이브러리", date=DATE, version="1.0",
            creator=[dict(name="안상선", role="author")], contributor=[dict(name="AI 보조 제작", role="assistant")],
            about=[n["id"] for n in nodes if n["type"] == "Topic"], basedOn=["ref-codeflare-pylib"], educationalLevel="입문",
            license="", url="https://adminmrobo.github.io/python_library_lab/index.html", registry="KG_00_registry 0.3", seeAlso="",
            suggestedCitation="안상선 (2026). 해 보면서 배우는 파이썬 라이브러리. v1.0.")
refs = [dict(id="ref-codeflare-pylib", type="graphic", title="Python Libraries | Ultimate Cheat Sheet (All Python Libraries and Their Uses)",
             author=[dict(literal="Codeflare")], issued={"date-parts": [[2026]]}, note="구성 참고. 설명·예제·그림은 새로 작성.", lab=dict(verified=dict(title=True, author=True)))]
d = os.path.join(ROOT, "kg", "pages")
os.makedirs(d, exist_ok=True)
for n, o in (("index.html.kg.json", kg), ("index.html.meta.json", meta), ("index.html.refs.json", refs)):
    json.dump(o, open(os.path.join(d, n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("kg nodes", len(nodes), "edges", len(edges))
