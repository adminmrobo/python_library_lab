CARD = dict(
    id="subplots", part=5, order=2, lib="matplotlib (subplots)", pip="pip install matplotlib", colab="기본 설치됨",
    title="여러 그림을 한 장에",
    role="그림판을 행·열로 나눠 막대·원·점 그래프를 한 장에 나란히 놓는다.",
    life="네 컷 만화",
    why="보고서 한 쪽에 그림 네 장을 따로 붙이면 크기가 제각각이에요. subplots는 같은 크기로 줄 맞춰 배치합니다.",
    code='''import matplotlib.pyplot as plt

menu  = ["Latte", "Tea", "Juice"]
sales = [36, 24, 15]
price = [4.0, 3.5, 5.0]

fig, ax = plt.subplots(1, 3, figsize=(9, 2.8))   # 1행 3열
ax[0].bar(menu, sales, color="#13733a")
ax[0].set_title("Sales")
ax[1].pie(sales, labels=menu, autopct="%d%%")
ax[1].set_title("Share")
ax[2].scatter(price, sales, s=80, color="#9b3fb5")
ax[2].set_title("Price vs Sales")
ax[2].set_xlabel("price")
plt.tight_layout()                                # 글자 겹침 정리
plt.show()
print("그림 수:", len(ax))''',
    prompts=[
        ("코드 만들기", "matplotlib subplots로 1행 3열 그림판을 만들어 왼쪽엔 막대, 가운데엔 원, 오른쪽엔 점 그래프를 그리는 코드를 써 줘. ax[0], ax[1]처럼 자리를 고르는 방법을 주석으로 설명해 줘."),
        ("결과 읽기", "원 그래프와 막대 그래프 중 메뉴별 비교에 어느 쪽이 더 정확하게 읽히는지, 그 이유를 알려 줘."),
    ],
    trap="그림 하나만 그릴 때는 plt.title, 여러 그림일 때는 ax[0].set_title처럼 이름이 바뀌어요(set_ 붙음). AI 코드에서 두 방식이 섞여 있으면 엉뚱한 그림에 제목이 붙습니다.",
    talk=[
        dict(who="x1", mood="think", text="원 그래프가 제일 예쁜데요?"),
        dict(who="moa", mood="smile", text="예쁘죠. 그런데 조각 크기 비교는 막대가 더 정확하게 읽혀요. 같은 숫자를 세 모양으로 비교해 봐요."),
    ],
)

def flow(ns, out):
    return dict(inp=["메뉴 3개", "판매량·가격"], does="subplots(1, 3)", out=["막대 · 원 · 점 3개"],
                caps=["같은 메뉴 데이터를 줘요.",
                      "subplots가 그림판을 1행 3열로 나누고, ax[0]·ax[1]·ax[2]에 각각 그려요.",
                      "한 장에 세 그림이 같은 높이로 나란히 놓였어요."])
