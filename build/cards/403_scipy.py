CARD = dict(
    id="scipy", part=4, order=3, lib="SciPy", pip="pip install scipy", colab="기본 설치됨",
    title="과학 계산 도구 모음",
    role="통계 검정, 적분, 최적화처럼 NumPy 위에서 하는 과학 계산을 함수로 제공한다.",
    life="실험실 공구 벽",
    why="'두 매장 평균 차이가 우연일까?' 같은 질문은 공식이 길어요. SciPy는 검증된 공식을 함수 하나로 줍니다.",
    code='''import numpy as np
from scipy import stats, integrate

a = np.array([12, 15, 11, 14, 13, 12, 14])   # 매장 A 하루 판매량
b = np.array([16, 18, 15, 17, 19, 16, 18])   # 매장 B

t, p = stats.ttest_ind(a, b)                 # 두 집단 평균 차이 검정
print("평균 A, B:", a.mean().round(2), b.mean().round(2))
print("p값:", round(p, 5))

area, err = integrate.quad(lambda x: x, 0, 1) # y=x 아래 넓이 (0~1)
print("적분 결과:", area)''',
    prompts=[
        ("코드 만들기", "SciPy로 두 매장의 7일 판매량 평균 차이를 t-검정하고, p값을 출력하는 코드를 써 줘. p값이 무슨 뜻인지 숫자 해석 문장도 함께 써 줘."),
        ("결과 읽기", "p값이 0.0005처럼 작게 나왔어. '매장 B가 더 잘 판다'고 말해도 되는지, 이 결론에 숨은 가정(표본 수, 비교한 기간 등)은 무엇인지 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="p값이 작다는 건 '차이가 우연이라고 보기 어렵다'는 뜻이지 '차이가 크다'는 뜻이 아니에요. 7일치만 봤다는 한계도 있어요. AI가 p값 하나로 결론을 단정하면 꼭 되물으세요.",
    note="원본 자료의 quad(lambda x:x, 0, 1) 예시는 맞아요. 결과는 (0.5, 아주 작은 오차) 두 값으로 나와서 area, err로 나눠 받았습니다.",
    talk=[
        dict(who="x2", mood="think", text="p값이 작으면 좋은 거예요?"),
        dict(who="moa", mood="think", text="'차이가 우연은 아닌 것 같다'는 신호예요. 좋고 나쁨은 아니에요. 뜻은 연구실 통계 페이지에서 차근차근 봐요."),
        dict(who="fly", mood="arms", text="7일치로? 다음 주도 그럴지는 몰라."),
    ],
)

def flow(ns, out):
    return dict(inp=["매장 A 7일", "매장 B 7일"], does="ttest_ind · quad", out=[f"p값 {round(float(ns['p']),5)}", f"적분 {ns['area']}"],
                caps=["두 매장의 판매량 숫자를 줘요.",
                      "SciPy가 두 평균의 차이가 우연으로 생길 확률(p값)을 계산해요.",
                      f"p값 {round(float(ns['p']),5)}: 이 정도 차이가 우연히 날 가능성은 아주 낮다는 뜻이에요. 단, 7일치라는 한계가 있어요."])
