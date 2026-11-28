CARD = dict(
    id="sklearn_split", part=7, order=2, lib="scikit-learn (분류·나누기)", pip="pip install scikit-learn", colab="기본 설치됨",
    title="연습 문제와 시험 문제 나누기",
    role="데이터를 연습용(train)과 시험용(test)으로 나누고, 분류 모델을 연습용으로만 배우게 한 뒤 시험용으로 채점한다.",
    life="기출문제로 공부하고 새 문제로 시험 보기",
    why="배운 데이터로 채점하면 점수가 부풀어요(7부 AI 판단 코너). 처음 보는 데이터로 채점해야 진짜 실력이 보입니다.",
    code='''from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_iris(return_X_y=True)          # 붓꽃 150송이, 꽃잎·꽃받침 크기 4개
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)
print("연습용:", len(X_tr), "송이 | 시험용:", len(X_te), "송이")

for depth in [1, 3, None]:                  # 나무 깊이를 바꿔 본다 (None = 끝까지)
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_tr, y_tr)
    print(f"깊이 {str(depth):4s} 연습 점수 {tree.score(X_tr, y_tr):.2f} | 시험 점수 {tree.score(X_te, y_te):.2f}")''',
    prompts=[
        ("코드 만들기", "scikit-learn으로 붓꽃 데이터를 7:3으로 나누고 결정나무 깊이를 1, 3, 끝까지로 바꿔 가며 연습 점수와 시험 점수를 비교하는 코드를 써 줘."),
        ("결과 읽기", "연습 점수는 1.00인데 시험 점수는 그보다 낮은 경우가 무슨 뜻인지(과적합), 이 출력에서 어떤 깊이를 고르면 좋을지 이유와 함께 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="random_state를 바꾸면 나누는 방법이 달라져 점수도 조금씩 바뀌어요. 점수 하나만 보고 결론 내지 말고 몇 번 나눠 보거나(cross_val_score) 범위로 보세요.",
    talk=[
        dict(who="x2", mood="think", text="깊이가 깊을수록 점수가 좋은 거 아니에요?"),
        dict(who="sia", mood="explain", text="연습 점수는 그래요. 시험 점수는 어느 깊이를 넘으면 더 안 오르거나 떨어져요. 출력에서 직접 확인해 보세요."),
    ],
)

def flow(ns, out):
    rows = [l for l in out.splitlines() if l.startswith("깊이")]
    last = rows[-1]
    return dict(inp=["붓꽃 150송이", "7:3 나누기"], does="train_test_split · DecisionTree", out=[r.replace("연습 점수", "연습").replace("시험 점수", "시험") for r in rows],
                caps=["데이터 전체를 연습용과 시험용으로 나눠요. 시험용은 숨겨 둬요.",
                      "결정나무가 연습용만 보고 '꽃잎 길이가 몇 이하면…' 같은 질문 목록을 만들어요.",
                      "깊이 1은 둘 다 낮고, 끝까지 자란 나무는 연습 점수 1.00. 시험 점수와 비교해야 진짜 실력이 보여요."])
