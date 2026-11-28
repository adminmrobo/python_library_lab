CARD = dict(
    id="xgboost", part=7, order=3, lib="XGBoost", pip="pip install xgboost", colab="기본 설치됨",
    title="나무 여러 그루로 더 정확하게",
    role="작은 결정나무를 차례로 여러 그루 만들어, 앞 나무가 틀린 부분을 다음 나무가 고치게 한다.",
    life="오답 노트를 보며 다시 푸는 스터디",
    why="나무 한 그루는 설명은 쉽지만 정확도에 한계가 있어요. 표 데이터 대회에서 자주 1등을 하는 방법이 이 '고쳐 가며 쌓기'(부스팅)입니다.",
    code='''from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

X, y = load_breast_cancer(return_X_y=True)        # 세포 측정값 30개 → 양성/악성
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=1)

one = DecisionTreeClassifier(max_depth=3, random_state=0).fit(X_tr, y_tr)
many = XGBClassifier(n_estimators=100, max_depth=3, learning_rate=0.1,
                     random_state=0).fit(X_tr, y_tr)

print("나무 1그루 시험 점수:", round(one.score(X_te, y_te), 3))
print("XGBoost 100그루 시험 점수:", round(many.score(X_te, y_te), 3))''',
    note="이 데이터는 scikit-learn에 들어 있는 교육용 공개 데이터예요. 실제 진단에 쓰는 예시가 아닙니다.",
    prompts=[
        ("코드 만들기", "scikit-learn 교육용 데이터로 결정나무 1그루와 XGBoost를 같은 연습·시험 데이터에서 비교하는 코드를 써 줘. n_estimators, max_depth, learning_rate가 무슨 뜻인지 주석으로 설명해 줘."),
        ("결과 읽기", "XGBoost 점수가 더 높게 나왔어. 이 차이가 의미 있는 차이인지 확인하려면 무엇을 더 해 봐야 하는지(교차 검증, 다른 random_state 등) 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="원본 자료의 AI&ML 쪽에는 XGBoost·LightGBM·CatBoost가 나란히 있어요. 셋 다 비슷한 부스팅 계열이라, 하나를 익히면 나머지는 쓰는 모양이 거의 같아요. 처음부터 셋을 다 깔 필요는 없습니다.",
    talk=[
        dict(who="x3", mood="think", text="(…?) 나무가 많으면 무조건 좋아요?"),
        dict(who="sia", mood="firm", text="아니요. 너무 많이, 너무 깊게 쌓으면 연습 데이터만 외워요. 시험 점수로 확인하는 건 똑같아요."),
        dict(who="robo", mood="wow", text="100그루! 1000그루면 더 좋겠지? 삐빅!"),
    ],
)

def flow(ns, out):
    a = round(ns["one"].score(ns["X_te"], ns["y_te"]), 3)
    b = round(ns["many"].score(ns["X_te"], ns["y_te"]), 3)
    return dict(inp=["측정값 30개 × 569건"], does="부스팅 (나무 100그루)", out=[f"1그루 {a}", f"100그루 {b}"],
                caps=["교육용 표 데이터를 연습·시험으로 나눠 줘요.",
                      "XGBoost가 작은 나무를 하나씩 더하며, 앞 나무들이 틀린 부분을 다음 나무가 고쳐요.",
                      f"시험 점수는 나무 1그루 {a}, 100그루 {b}. 같은 시험 문제로 비교했어요."])
