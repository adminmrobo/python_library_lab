CARD = dict(
    id="collections", part=2, order=2, lib="collections", pip="표준 라이브러리", colab="설치 필요 없음",
    title="개수 세기와 묶어 담기",
    role="Counter로 많이 나온 것을 세고, defaultdict로 같은 종류끼리 묶어 담는다.",
    life="투표함 개표와 분류함",
    why="for문과 if문으로 셀 수도 있지만 열 줄이 넘어가요. Counter는 한 줄로 세고 순위까지 매깁니다.",
    code='''from collections import Counter, defaultdict

reviews = "맛있다 친절 맛있다 비싸다 맛있다 친절 느리다 맛있다"
words = reviews.split()

count = Counter(words)
print("단어 수:", count)
print("상위 2개:", count.most_common(2))

# 메뉴를 분류별로 묶어 담기
menu = [("coffee", "아메리카노"), ("tea", "녹차"), ("coffee", "라떼")]
box = defaultdict(list)          # 처음 보는 분류면 빈 목록을 알아서 만든다
for kind, name in menu:
    box[kind].append(name)
print(dict(box))''',
    prompts=[
        ("코드 만들기", "파이썬 collections.Counter로 리뷰 단어 목록에서 가장 많이 나온 단어 3개를 뽑고, defaultdict(list)로 메뉴를 분류별로 묶는 코드를 써 줘. 같은 일을 Counter 없이 for문으로 하면 어떻게 되는지도 비교해서 보여 줘."),
        ("결과 읽기", "Counter 출력의 most_common 결과를 표로 바꿔 설명해 주고, 리뷰 분석에서 이런 단순 개수 세기의 한계(예: '안 맛있다')도 알려 줘."),
    ],
    trap="'맛있다'와 '맛있어요'는 Counter에게 다른 단어예요. 그리고 '안 맛있다'를 띄어 쓰면 '맛있다'가 하나 더 세어져요. 단순 개수는 출발점일 뿐, 뜻까지 알려 주지는 않아요.",
    talk=[
        dict(who="x3", mood="think", text="(…) 엑셀 COUNTIF랑 비슷한 거예요?"),
        dict(who="asst", mood="report", text="네, 모든 단어에 COUNTIF를 한 번에 거는 셈이에요. 순위 정렬까지 해 줘요."),
    ],
)

def flow(ns, out):
    top = ns["count"].most_common(1)[0]
    return dict(inp=["리뷰 단어 8개", "메뉴 3개"], does="Counter · defaultdict", out=[f"1위 '{top[0]}' {top[1]}번", "분류별 묶음"],
                caps=["리뷰를 단어로 나눈 목록을 줘요.",
                      "Counter가 단어마다 개수를 세고 많은 순서로 줄 세워요.",
                      f"'{top[0]}'가 {top[1]}번으로 1위예요. 메뉴는 coffee·tea 묶음으로 나뉘었어요."])
