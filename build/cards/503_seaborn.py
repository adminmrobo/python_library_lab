CARD = dict(
    id="seaborn", part=5, order=3, lib="seaborn", pip="pip install seaborn", colab="기본 설치됨",
    title="통계 그림을 한 줄로",
    role="pandas 표를 받아 분포·비교·관계를 보여 주는 통계 그림을 짧은 코드로 그린다.",
    life="통계 그래프 전용 스티커북",
    why="matplotlib으로 '메뉴별 분포를 상자 그림으로' 그리려면 열 줄이 넘어요. seaborn은 표와 열 이름만 주면 됩니다.",
    code='''import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
df = pd.DataFrame({
    "menu": ["Latte"] * 30 + ["Tea"] * 30,
    "minutes": np.r_[rng.normal(4, 1, 30), rng.normal(2.5, 0.6, 30)].round(1),
})                                   # 메뉴별 만드는 데 걸린 시간 (가짜 데이터)

plt.figure(figsize=(5, 3))
sns.boxplot(data=df, x="menu", y="minutes")
plt.title("Making time by menu")
plt.show()
print(df.groupby("menu")["minutes"].median())''',
    prompts=[
        ("코드 만들기", "seaborn으로 메뉴별 제조 시간 분포를 상자 그림(boxplot)으로 그리는 코드를 써 줘. 연습용 가짜 데이터는 numpy로 만들고, 상자의 가운데 선·상자·수염이 각각 무엇인지 주석으로 설명해 줘."),
        ("결과 읽기", "상자 그림에서 라떼의 상자가 더 길다는 건 무슨 뜻인지, 매장 운영 입장에서 한 문장으로 해석해 줘.\n[그림 설명 또는 출력 붙여 넣기]"),
    ],
    trap="seaborn은 '표 + 열 이름'을 받는 게 기본이에요. 열 이름 철자가 하나만 틀려도 오류가 나요(Minutes ≠ minutes). 그리고 이 데이터는 연습용으로 지어낸 값입니다.",
    talk=[
        dict(who="x3", mood="think", text="(…?) 상자 위아래 점들은 뭐예요?"),
        dict(who="moa", mood="report", text="다른 값들보다 많이 떨어진 값이에요. 실수인지 진짜 특별한 날인지는 사람이 확인해야 해요."),
    ],
)

def flow(ns, out):
    m = ns["df"].groupby("menu")["minutes"].median()
    return dict(inp=["60줄 표 (menu, minutes)"], does="sns.boxplot", out=[f"Latte 중앙 {m['Latte']}분", f"Tea 중앙 {m['Tea']}분"],
                caps=["메뉴와 제조 시간이 든 표를 통째로 줘요.",
                      "seaborn이 메뉴끼리 나눠 가운데 값·흩어진 범위를 상자 모양으로 그려요.",
                      f"라떼는 가운데 {m['Latte']}분, 차는 {m['Tea']}분. 라떼 상자가 더 길어 시간이 들쭉날쭉해요."])
