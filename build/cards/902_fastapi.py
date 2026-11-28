CARD = dict(
    id="fastapi", part=9, order=2, lib="FastAPI", pip="pip install fastapi", colab="대개 설치됨 (서버 실행은 내 PC 권장)",
    title="계산을 웹 주소로 열어 주기 (API)",
    role="파이썬 함수를 웹 주소에 연결해, 다른 프로그램이 요청을 보내 결과를 받아 가게 한다.",
    life="주문 창구를 여는 일",
    why="내 노트북 안의 예측 함수는 나만 쓸 수 있어요. API로 열어 두면 앱·웹사이트·다른 팀 프로그램이 함께 씁니다.",
    run="pc",
    code='''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/price")                       # 주소 /price 로 들어오면 이 함수가 답한다
def price(menu: str, qty: int = 1):
    table = {"latte": 4500, "tea": 3500}
    return {"menu": menu, "qty": qty, "total": table.get(menu, 0) * qty}

# 서버를 켜지 않고 시험 손님(TestClient)으로 요청을 보내 본다
client = TestClient(app)
r = client.get("/price", params={"menu": "latte", "qty": 3})
print(r.status_code, r.json())
r2 = client.get("/price", params={"menu": "tea", "qty": "many"})
print(r2.status_code, r2.json()["detail"][0]["msg"])''',
    note="실제 서비스는 내 PC 터미널에서 uvicorn main:app --reload 로 서버를 켜고, 브라우저에서 http://127.0.0.1:8000/docs 를 열면 자동 설명서가 보여요.",
    prompts=[
        ("코드 만들기", "FastAPI로 메뉴와 수량을 받아 합계를 돌려주는 /price API를 만들고, TestClient로 시험 요청을 보내는 코드를 써 줘. 내 PC에서 uvicorn으로 실행하는 방법과 /docs 페이지도 알려 줘."),
        ("결과 읽기", "qty에 'many'를 보냈더니 422가 나왔어. 422가 무슨 뜻이고, FastAPI가 이 검사를 어떻게 자동으로 했는지(Pydantic과의 관계) 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="ASGI 서버(uvicorn) 없이 app만 만들면 아무 일도 안 일어나요. 원본 자료의 'ASGI & Deployment' 상자도 같은 말을 해요. 그리고 외부에 공개하는 API에는 인증과 요청 수 제한을 꼭 둡니다.",
    talk=[
        dict(who="x2", mood="think", text="@app.get 위의 @는 뭐예요?"),
        dict(who="sia", mood="explain", text="'이 함수를 이 주소에 걸어 둬'라는 표시예요(데코레이터). 창구 위에 번호표를 붙이는 것과 같아요."),
        dict(who="fly", mood="point", text="'many' 같은 값이 들어와도 서버가 안 죽는지 꼭 시험해 봐."),
    ],
)

def flow(ns, out):
    a, b = out.splitlines()[:2]
    return dict(inp=["GET /price?menu=latte&qty=3"], does="@app.get → price()", out=[f"200 · total {ns['r'].json()['total']}", b.split(" ", 1)[0] + " 거절 (qty='many')"],
                caps=["다른 프로그램이 주소와 조건을 담아 요청을 보내요.",
                      "FastAPI가 주소에 걸린 함수를 찾아 실행하고, 값의 모양도 자동으로 검사해요.",
                      "정상 요청은 200과 JSON 답, 수량에 글자를 보낸 요청은 422(값이 이상함)로 돌려보냈어요."])
