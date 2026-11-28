CARD = dict(
    id="sympy", part=4, order=4, lib="SymPy", pip="pip install sympy", colab="기본 설치됨",
    title="문자식 그대로 풀기",
    role="x 같은 기호를 숫자로 바꾸지 않고 그대로 인수분해·전개·방정식 풀이·미분을 한다.",
    life="풀이 과정을 써 주는 수학 노트",
    why="NumPy는 숫자를 넣어야 계산해요. '이익 = 0이 되는 가격은?'처럼 식 자체를 풀 때는 SymPy가 맞습니다.",
    code='''import sympy as sp

x = sp.Symbol("x")

print("인수분해:", sp.factor(x**2 - 1))
print("전개:", sp.expand((x + 2)**2))
print("방정식 x^2 - 4 = 0 의 해:", sp.solve(x**2 - 4, x))

# 가격 x원일 때 이익 = (x - 1000) * (5000 - x)  → 이익이 가장 큰 가격?
profit = (x - 1000) * (5000 - x)
best = sp.solve(sp.diff(profit, x), x)      # 기울기(미분)가 0인 곳
print("이익 최대 가격:", best, "원")''',
    prompts=[
        ("코드 만들기", "SymPy로 x²-1 인수분해, (x+2)² 전개, x²-4=0 풀이, 그리고 이익식 (x-1000)(5000-x)가 최대가 되는 x를 미분으로 찾는 코드를 써 줘."),
        ("결과 읽기", "이익식을 미분해서 0이 되는 곳이 왜 '이익이 가장 큰 가격'인지, 학교에서 배운 이차함수 꼭짓점과 연결해 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="x를 Symbol로 만들지 않고 바로 x**2를 쓰면 'x가 정의되지 않았다'(NameError) 오류가 나요. SymPy에서는 기호부터 선언합니다.",
    talk=[
        dict(who="x1", mood="joy", text="(반짝) 학교 수학 숙제를 시켜도 돼요?"),
        dict(who="moa", mood="smile", text="되긴 해요. 그런데 손으로 한 번 풀어 보고 SymPy로 맞춰 보는 게 진짜 공부예요. 꼭짓점 3000원, 손으로도 나오죠?"),
    ],
)

def flow(ns, out):
    return dict(inp=["x² - 1", "(x-1000)(5000-x)"], does="factor · solve · diff", out=["(x - 1)(x + 1)", f"최대 가격 {ns['best'][0]}원"],
                caps=["숫자 대신 문자 x가 든 식을 줘요.",
                      "SymPy가 식을 기호 그대로 정리하고, 미분해서 기울기 0인 곳을 찾아요.",
                      f"이익이 가장 큰 가격은 {ns['best'][0]}원. 이차함수 꼭짓점 (1000+5000)÷2와 같아요."])
