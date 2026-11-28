CARD = dict(
    id="json", part=2, order=3, lib="json", pip="표준 라이브러리", colab="설치 필요 없음",
    title="프로그램끼리 주고받는 글자 (JSON)",
    role="파이썬의 사전·목록을 JSON 글자로 바꾸고(dumps), JSON 글자를 다시 사전으로 읽는다(loads).",
    life="택배 상자 포장과 개봉",
    why="웹 서비스, 설정 파일, AI 응답은 대부분 JSON이에요. 사전을 그대로 보낼 수는 없어서 글자로 포장해야 합니다.",
    code='''import json

order = {"id": 101, "menu": ["라떼", "쿠키"], "paid": True}

text = json.dumps(order, ensure_ascii=False)   # 사전 → JSON 글자 (한글 그대로)
print("보내는 글자:", text)
print("자료형:", type(text).__name__)

back = json.loads(text)                        # JSON 글자 → 사전
print("다시 꺼낸 메뉴 첫째:", back["menu"][0])
print("True 표기 차이:", json.dumps(True), "vs 파이썬", True)''',
    prompts=[
        ("코드 만들기", "파이썬 json으로 주문 정보 사전을 JSON 글자로 바꾸고 다시 사전으로 읽는 코드를 써 줘. 한글이 \\u 코드로 깨지지 않게 하고, 파일(order.json)로 저장하고 읽는 방법도 함께 보여 줘."),
        ("결과 읽기", "이 출력에서 파이썬의 True와 JSON의 true가 다르게 보이는 이유, dumps와 dump(s 없음)의 차이를 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="ensure_ascii=False를 빼면 '라떼'가 \\ub77c\\ub5bc처럼 보여요. 고장이 아니라 영문자만 쓰는 안전 모드입니다. 사람이 읽을 파일이면 False로 주세요.",
    talk=[
        dict(who="x2", mood="think", text="사전이랑 JSON이 거의 똑같이 생겼는데 뭐가 달라요?"),
        dict(who="asst", mood="report", text="사전은 파이썬 안에서만 쓰는 물건, JSON은 어느 언어든 읽는 글자예요. 생긴 건 비슷해도 하나는 상자, 하나는 운송장이에요."),
    ],
)

def flow(ns, out):
    return dict(inp=["주문 사전 {id, menu, paid}"], does="dumps ↔ loads", out=[ns["text"][:28] + "…", f"메뉴 첫째: {ns['back']['menu'][0]}"],
                caps=["파이썬 사전을 줘요. 그대로는 다른 프로그램에 보낼 수 없어요.",
                      "json이 사전을 글자로 포장(dumps)하고, 받은 글자를 다시 풀어요(loads).",
                      f"포장한 자료형은 {type(ns['text']).__name__}(글자). 풀면 다시 사전이라 back['menu'][0]처럼 꺼낼 수 있어요."])
