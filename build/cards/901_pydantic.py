CARD = dict(
    id="pydantic", part=9, order=1, lib="Pydantic", pip="pip install pydantic", colab="기본 설치됨",
    title="들어온 값이 맞는 모양인지 검사",
    role="'나이는 숫자, 이메일은 글자'처럼 데이터 모양을 정해 두고, 들어온 값을 검사하고 알맞게 바꾼다.",
    life="출입구의 신분증 검사대",
    why="남이 보낸 값에는 '스물', 빈 값, 음수 같은 이상한 값이 꼭 섞여요. 계산 전에 걸러야 뒤에서 엉뚱한 결과가 안 나옵니다.",
    code='''from pydantic import BaseModel, Field, ValidationError

class Order(BaseModel):
    menu: str
    qty: int = Field(gt=0, le=20)     # 1잔 이상 20잔 이하
    price: float

ok = Order(menu="Latte", qty="3", price=4500)   # 글자 "3"은 숫자 3으로 바꿔 준다
print("통과:", ok)
print("합계:", ok.qty * ok.price)

for bad in [dict(menu="Tea", qty="세 잔", price=3500),
            dict(menu="Tea", qty=0, price=3500)]:
    try:
        Order(**bad)
    except ValidationError as e:
        print("거절:", e.errors()[0]["loc"], "-", e.errors()[0]["msg"])''',
    prompts=[
        ("코드 만들기", "Pydantic BaseModel로 주문(메뉴 글자, 수량 1~20 정수, 가격 실수)을 정의하고, 올바른 값과 잘못된 값을 넣어 검사 결과를 보여 주는 코드를 써 줘. 오류 메시지를 한국어로 바꿔 출력하는 방법도 알려 줘."),
        ("결과 읽기", "Pydantic이 '3'은 통과시키고 '세 잔'은 거절한 이유를 설명해 줘. 이렇게 자동으로 바꿔 주는 것이 위험할 수 있는 경우도 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="Pydantic은 기본으로 '바꿀 수 있으면 바꿔 주는' 너그러운 모드예요. 글자 '3'이 숫자 3으로 통과돼요. 엄격히 막으려면 strict 모드를 씁니다. 원본 자료의 TypeAdapter(int).validate_python('42') → 42 예시도 같은 이유예요.",
    talk=[
        dict(who="x1", mood="think", text="if문으로 검사하면 안 돼요?"),
        dict(who="sia", mood="explain", text="항목이 세 개면 if문도 괜찮아요. 서른 개가 되면 규칙을 표처럼 한곳에 적어 두는 Pydantic이 덜 틀려요."),
    ],
)

def flow(ns, out):
    rej = [l for l in out.splitlines() if l.startswith("거절")]
    return dict(inp=["qty='3'", "qty='세 잔'", "qty=0"], does="BaseModel 검사", out=["통과 qty=3", "거절 '세 잔'", "거절 0잔"],
                caps=["주문 값 세 가지를 줘요. 하나는 정상, 둘은 이상한 값이에요.",
                      "Pydantic이 정해 둔 모양(자료형·범위)과 비교해요. 바꿀 수 있는 건 바꾸고, 안 되면 거절해요.",
                      "'3'은 숫자로 바뀌어 통과, '세 잔'과 0잔은 이유와 함께 거절됐어요."])
