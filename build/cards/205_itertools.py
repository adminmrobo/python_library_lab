CARD = dict(
    id="itertools", part=2, order=5, lib="itertools", pip="표준 라이브러리", colab="설치 필요 없음",
    title="조합·순열·모든 경우 만들기",
    role="여러 목록에서 가능한 짝·순서·조합을 빠짐없이 만들어 준다.",
    life="세트 메뉴 구성표",
    why="for문을 두세 겹 겹치면 실수가 잦아요. itertools는 '모든 경우'를 이름 하나로 만들어 줍니다.",
    code='''from itertools import combinations, permutations, product

menu = ["Coffee", "Tea", "Juice", "Cake"]

pairs = list(combinations(menu, 2))       # 2개 고르기, 순서 상관 없음
print("2개 조합:", len(pairs), "가지 →", pairs[:3], "...")

orders = list(permutations(menu, 2))      # 2개 고르기, 순서도 구분
print("2개 순열:", len(orders), "가지")

sets = list(product(["S", "L"], ["Hot", "Ice"]))   # 크기 × 온도 모든 짝
print("옵션 짝:", sets)''',
    prompts=[
        ("코드 만들기", "파이썬 itertools로 메뉴 4개 중 2개를 고르는 조합, 순열, 그리고 크기(S/L)×온도(Hot/Ice) 옵션의 모든 짝을 만드는 코드를 써 줘. 각각 개수도 출력해 줘."),
        ("결과 읽기", "조합이 6가지, 순열이 12가지로 나온 이유를 학교에서 배운 nCr, nPr 공식으로 손계산해서 보여 줘."),
    ],
    trap="목록이 길어지면 경우의 수가 폭발해요. 메뉴 30개에서 5개 고르는 조합만 14만 가지가 넘습니다. list()로 한꺼번에 만들기 전에 개수부터 계산해 보세요.",
    talk=[
        dict(who="x2", mood="think", text="조합이랑 순열, 학교에서 배운 그거예요?"),
        dict(who="asst", mood="report", text="맞아요. 4C2 = 6, 4P2 = 12. 손으로 계산한 값과 코드가 낸 값이 같은지 맞춰 보세요."),
    ],
)

def flow(ns, out):
    return dict(inp=["메뉴 4개", "S/L × Hot/Ice"], does="combinations · permutations · product", out=[f"조합 {len(ns['pairs'])}가지", f"순열 {len(ns['orders'])}가지", f"옵션 {len(ns['sets'])}짝"],
                caps=["고를 대상 목록을 줘요.",
                      "itertools가 순서를 따지는지, 여러 목록을 곱하는지에 따라 경우를 빠짐없이 만들어요.",
                      f"4개 중 2개 조합 {len(ns['pairs'])}가지(4×3÷2), 순열 {len(ns['orders'])}가지(4×3), 옵션 {len(ns['sets'])}짝(2×2)."])
