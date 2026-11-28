CARD = dict(
    id="sklearn_reg", part=7, order=1, lib="scikit-learn (회귀)", pip="pip install scikit-learn", colab="기본 설치됨",
    title="직선으로 숫자 예측하기",
    role="데이터를 보고 가장 잘 맞는 직선을 찾아(fit), 새 값의 결과를 예측한다(predict).",
    life="눈대중으로 긋던 추세선을 자로 정확히 긋기",
    why="'광고비를 더 쓰면 매출이 얼마나 오를까'를 감으로 말하면 사람마다 달라요. 데이터에 맞는 직선을 찾으면 근거 있는 숫자가 나옵니다.",
    code='''import numpy as np
from sklearn.linear_model import LinearRegression

ad    = np.array([[1], [2], [3], [4], [5]])      # 광고비 (백만 원) - 2차원 모양
sales = np.array([12, 15, 21, 23, 29])           # 매출 (백만 원)

model = LinearRegression()
model.fit(ad, sales)                             # 1) 배우기

print("기울기:", model.coef_[0].round(2))       # 광고비 1 늘 때 매출 증가
print("절편:", model.intercept_.round(2))
print("광고비 6이면 예측 매출:", model.predict([[6]]).round(1))   # 2) 맞혀 보기
print("설명력 R^2:", round(model.score(ad, sales), 3))          # 3) 채점''',
    prompts=[
        ("코드 만들기", "scikit-learn LinearRegression으로 광고비(1~5)와 매출 데이터를 학습해 기울기·절편을 구하고, 광고비 6일 때 매출을 예측하는 코드를 써 줘. X가 왜 [[1],[2],...] 처럼 2차원이어야 하는지도 주석으로 설명해 줘."),
        ("결과 읽기", "기울기 4.2, 절편 7.4를 '광고비를 100만 원 더 쓰면…' 같은 업무 문장으로 해석해 줘. 그리고 광고비 50일 때 예측을 믿기 어려운 이유도 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="X를 [1, 2, 3, 4, 5]처럼 1차원으로 주면 'Expected 2D array' 오류가 나요. 열이 하나여도 표 모양(2차원)으로 줍니다. 그리고 배운 범위(1~5) 밖, 예를 들어 50을 넣으면 직선은 그냥 계속 올라가요. 현실은 그렇지 않을 수 있어요.",
    talk=[
        dict(who="x1", mood="think", text="학교에서 배운 y = ax + b 맞죠?"),
        dict(who="sia", mood="explain", text="네. a가 기울기, b가 절편이에요. 손으로 점 다섯 개를 찍고 자를 대 본 다음, 코드 값과 비교해 보세요."),
        dict(who="robo", mood="happy", text="광고비 100이면 매출 427! 삐빅, 부자다!"),
        dict(who="fly", mood="arms", text="1에서 5까지만 보고 100을 말해? 그건 예측이 아니라 상상이야."),
    ],
)

def flow(ns, out):
    m = ns["model"]
    return dict(inp=["광고비 1~5", "매출 5개"], does="fit → predict → score", out=[f"y = {m.coef_[0]:.1f}x + {m.intercept_:.1f}", f"광고비 6 → {m.predict([[6]])[0]:.1f}"],
                caps=["광고비와 매출 짝 다섯 개를 줘요.",
                      "scikit-learn이 점들과의 거리 합이 가장 작은 직선을 찾아요(fit).",
                      f"직선은 y = {m.coef_[0]:.1f}x + {m.intercept_:.1f}. 광고비 6이면 매출 약 {m.predict([[6]])[0]:.1f}로 예측해요."])
