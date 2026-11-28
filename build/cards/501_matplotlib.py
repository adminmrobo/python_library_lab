CARD = dict(
    id="matplotlib", part=5, order=1, lib="matplotlib", pip="pip install matplotlib", colab="기본 설치됨",
    title="선 그래프 기본 그림",
    role="가로·세로 값의 짝으로 점을 찍고 이어 선·막대·점 그래프를 그린다. 파이썬 그래프의 기본 바탕이다.",
    life="모눈종이와 자",
    why="숫자 7개는 표로 봐도 되지만, 오르내림은 그림이 훨씬 빨라요. 다른 그래프 도구도 대부분 matplotlib 위에서 돌아갑니다.",
    code='''import matplotlib.pyplot as plt

days  = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
latte = [12, 15, 11, 14, 13, 22, 25]
tea   = [8, 7, 9, 8, 10, 12, 11]

plt.figure(figsize=(6, 3.2))
plt.plot(days, latte, marker="o", label="Latte")
plt.plot(days, tea, marker="s", label="Tea")
plt.title("Cups sold per day")     # Colab 한글 깨짐을 피해 영어로
plt.ylabel("cups")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
print("가장 많이 판 날(라떼):", days[latte.index(max(latte))])''',
    prompts=[
        ("코드 만들기", "matplotlib으로 요일별 라떼·차 판매량을 선 그래프 두 줄로 그리는 코드를 써 줘. 제목·축 이름·범례는 영어로, 주석은 한국어로 달아 줘."),
        ("결과 읽기", "이 그래프를 보고 주말 판매가 평일과 어떻게 다른지 두 문장으로 요약해 줘. 그래프에서 확실히 말할 수 있는 것과 없는 것을 나눠 줘.\n[그래프 설명 또는 숫자 붙여 넣기]"),
    ],
    trap="plt.plot(가로, 세로)에서 두 목록 길이가 다르면 오류가 나요(5부 AI 판단 코너). 그리고 Colab에서 제목을 한글로 쓰면 □□로 깨질 수 있어요.",
    talk=[
        dict(who="x2", mood="think", text="plt는 그림판 같은 거예요?"),
        dict(who="moa", mood="report", text="네. plot으로 그리고, title로 제목 달고, show로 보여 줘요. 순서대로 한 줄씩 쌓는 방식이에요."),
    ],
)

def flow(ns, out):
    return dict(inp=["요일 7개", "라떼·차 판매량"], does="plot · title · legend", out=["선 그래프 2줄", out.split(":")[-1].strip() + " 최고"],
                caps=["가로(요일)와 세로(판매량) 값을 짝지어 줘요.",
                      "matplotlib이 짝마다 점을 찍고 선으로 이어요. 제목·범례는 한 줄씩 더해요.",
                      "주말에 라떼가 크게 오르는 모양이 한눈에 보여요. 표로는 바로 안 보이던 흐름이에요."])
