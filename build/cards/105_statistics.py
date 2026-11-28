CARD = dict(
    id="statistics", part=1, order=5, lib="statistics", pip="표준 라이브러리", colab="설치 필요 없음",
    title="평균·중앙값·표준편차",
    role="숫자 목록의 대표값(평균, 중앙값, 최빈값)과 흩어진 정도(표준편차)를 구한다.",
    life="성적표 맨 아래 요약 줄",
    why="합계 ÷ 개수는 직접 짤 수 있지만, 중앙값과 표준편차는 실수하기 쉬워요. 숫자가 적을 때는 설치 없이 statistics로 충분합니다.",
    code='''import statistics as st

# 한 주 동안 하루 판매량 (일요일에 단체 주문 100잔)
cups = [12, 15, 11, 14, 13, 12, 100]

print("평균  :", round(st.mean(cups), 1))
print("중앙값:", st.median(cups))
print("최빈값:", st.mode(cups))
print("표준편차:", round(st.stdev(cups), 1))''',
    prompts=[
        ("코드 만들기", "파이썬 statistics로 판매량 [12, 15, 11, 14, 13, 12, 100]의 평균, 중앙값, 최빈값, 표준편차를 구하는 코드를 써 줘. 소수 첫째 자리까지 반올림해 줘."),
        ("결과 읽기", "이 판매량에서 평균과 중앙값이 크게 다른데, '보통 하루 판매량'을 보고할 때 어느 값을 써야 하는지 이유와 함께 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="평균은 튀는 값 하나(100잔)에 크게 끌려가요. 보고서에 평균만 쓰면 '보통 하루'를 부풀려 말하게 됩니다. 평균과 중앙값을 함께 보세요.",
    talk=[
        dict(who="x2", mood="think", text="평균이 25.3인데 실제로 그만큼 판 날은 하루도 없어요."),
        dict(who="asst", mood="report", text="맞아요. 그래서 한가운데 값인 중앙값 13이 '보통 하루'에 더 가까워요."),
        dict(who="fly", mood="point", text="평균만 들고 오면 나는 꼭 되물을 거야. 튀는 값 있었어?"),
    ],
)

def flow(ns, out):
    import statistics as st
    c = ns["cups"]
    return dict(inp=["판매량 7일치", "(하루 100잔)"], does="mean · median · stdev", out=[f"평균 {round(st.mean(c),1)}", f"중앙값 {st.median(c)}"],
                caps=["한 주 판매량을 목록으로 줘요. 일요일에 단체 주문 100잔이 섞여 있어요.",
                      "statistics가 대표값과 흩어진 정도를 계산해요.",
                      f"평균은 {round(st.mean(c),1)}잔, 중앙값은 {st.median(c)}잔. 100잔 하나가 평균을 크게 끌어올렸어요."])
