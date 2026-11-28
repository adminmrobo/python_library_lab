CARD = dict(
    id="plotly", part=5, order=4, lib="Plotly", pip="pip install plotly", colab="기본 설치됨",
    title="마우스로 살펴보는 그림",
    role="마우스를 올리면 값이 뜨고, 확대·이동이 되는 움직이는 그래프를 만든다.",
    life="손가락으로 늘려 보는 지도 앱",
    why="보고서용 고정 그림은 matplotlib, 사람들이 직접 만져 보며 살펴볼 그림은 Plotly가 편해요.",
    code='''import plotly.express as px

data = dict(
    price=[4.0, 3.5, 5.0, 4.5, 3.0],
    sales=[36, 24, 15, 30, 28],
    menu=["Latte", "Tea", "Juice", "Mocha", "Coffee"],
)
fig = px.scatter(data, x="price", y="sales", text="menu",
                 title="Price vs Sales (hover me in Colab)")
fig.update_traces(textposition="top center", marker_size=12)
fig.show()          # Colab에서는 움직이는 그림이 뜬다
print("그림 속 점 개수:", len(fig.data[0].x))''',
    note="이 페이지의 결과 그림은 Colab 화면을 그대로 찍은 정지 그림이에요. Colab에서는 점에 마우스를 올리면 값이 뜹니다.",
    prompts=[
        ("코드 만들기", "Plotly Express로 메뉴별 가격과 판매량을 점 그래프로 그리고, 점 위에 메뉴 이름을 표시하는 코드를 써 줘. 마우스를 올렸을 때 보이는 정보도 바꾸는 방법을 알려 줘."),
        ("결과 읽기", "이 그래프를 HTML 파일로 저장해서 동료에게 보내는 방법과, 받은 사람이 파이썬 없이 열 수 있는지 알려 줘."),
    ],
    trap="Plotly 그림은 브라우저에서 움직이는 그림이라 일반 그림 파일(PNG)로 저장하려면 kaleido라는 도구를 더 깔아야 해요. HTML로 저장(fig.write_html)하면 추가 설치 없이 보낼 수 있습니다.",
    talk=[
        dict(who="x2", mood="joy", text="(반짝) 움직여요!"),
        dict(who="moa", mood="guide", text="발표 자료엔 고정 그림, 함께 살펴보는 자리엔 움직이는 그림. 쓰임에 맞춰 골라요."),
    ],
)

def flow(ns, out):
    return dict(inp=["메뉴 5개 가격·판매량"], does="px.scatter · show", out=["움직이는 점 그래프", "점 5개"],
                caps=["메뉴별 가격과 판매량을 줘요.",
                      "Plotly가 브라우저에서 움직이는 그림을 만들어요. 마우스를 올리면 값이 떠요.",
                      "비쌀수록 덜 팔리는 경향이 보이지만, 모카처럼 예외도 있어요."])
