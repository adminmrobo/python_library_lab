CARD = dict(
    id="numpy", part=4, order=1, lib="NumPy", pip="pip install numpy", colab="기본 설치됨",
    title="숫자 묶음을 한 번에 계산",
    role="같은 종류 숫자를 줄 세운 배열(array)을 만들어, for문 없이 값마다 한 번에 계산한다.",
    life="숫자만 담는 나눔 트레이",
    why="리스트로 7일치 판매량에 가격을 곱하려면 for문이 필요해요. NumPy는 배열 전체에 한 번에 곱하고, 숫자가 백만 개여도 빠릅니다.",
    code='''import numpy as np

cups  = np.array([12, 15, 11, 14, 13, 12, 20])   # 7일 판매량
price = 4500

sales = cups * price            # 값마다 곱하기 (for문 없음)
print("하루 매출:", sales)
print("합계:", sales.sum(), "| 평균:", sales.mean().round(1))
print("6만 원 이상인 날:", (sales >= 60000).sum(), "일")

week = cups.reshape(1, 7)       # 1줄 7열 표 모양으로
print("모양(shape):", cups.shape, "→", week.shape)''',
    prompts=[
        ("코드 만들기", "NumPy로 7일 판매량 배열에 가격 4500원을 곱해 하루 매출을 만들고, 합계·평균·6만 원 이상인 날 수를 구하는 코드를 써 줘. 같은 일을 파이썬 리스트와 for문으로 했을 때와 비교해 줘."),
        ("결과 읽기", "NumPy 출력에서 배열이 쉼표 없이 [54000 67500 ...] 모양으로 보이는 이유와 shape (7,)과 (1, 7)의 차이를 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="(sales >= 60000)은 True/False 배열이에요. 여기에 sum()을 하면 True를 1로 세서 '조건을 만족한 날 수'가 나와요. 조건을 바꿔 보며 날 수가 어떻게 달라지는지 확인해 보세요.",
    talk=[
        dict(who="x1", mood="think", text="리스트에 4500을 곱하면 안 돼요?"),
        dict(who="moa", mood="report", text="리스트 * 4500은 리스트를 4500번 이어 붙여요! 값마다 곱하려면 NumPy 배열이 필요해요."),
        dict(who="robo", mood="calc", text="삐빅. 백만 개도 한 번에 곱한다. 숫자는 많을수록 좋지!"),
    ],
)

def flow(ns, out):
    return dict(inp=["판매량 7개", "× 4500"], does="배열 계산 · sum · mean", out=[f"합계 {ns['sales'].sum():,}", f"평균 {ns['sales'].mean():,.1f}"],
                caps=["판매량 숫자 7개를 배열로 만들어 줘요.",
                      "NumPy가 7개 모두에 4500을 한 번에 곱하고, 합계와 평균을 내요.",
                      f"한 주 매출 합계는 {ns['sales'].sum():,}원. for문 없이 한 줄로 나왔어요."])
