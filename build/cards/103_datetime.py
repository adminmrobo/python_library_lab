CARD = dict(
    id="datetime", part=1, order=3, lib="datetime", pip="표준 라이브러리", colab="설치 필요 없음",
    title="날짜 계산과 요일",
    role="날짜·시각을 만들고, 더하고 빼고, 원하는 모양의 글자로 바꾼다.",
    life="달력과 손목시계",
    why="'3월 28일 + 10일'을 손으로 세면 달이 바뀌는 곳에서 자주 틀려요. datetime은 달·윤년을 알아서 계산합니다.",
    code='''from datetime import date, timedelta

open_day = date(2026, 3, 28)              # 가게 개업일
event = open_day + timedelta(days=10)      # 10일 뒤 행사
print("행사일:", event)
print("요일 번호(월=0):", event.weekday())
print("보기 좋게:", event.strftime("%Y년 %m월 %d일"))

# 두 날짜 사이 며칠?
d_day = date(2026, 12, 25) - open_day
print("크리스마스까지:", d_day.days, "일")''',
    prompts=[
        ("코드 만들기", "파이썬 datetime으로 개업일 2026-03-28에서 10일 뒤 날짜와 요일, 그리고 2026-12-25까지 남은 날수를 계산하는 코드를 써 줘. from datetime import date, timedelta 모양으로 불러와 줘."),
        ("결과 읽기", "이 출력에서 weekday()가 숫자로 나오는 이유와, 숫자를 '월·화·수' 같은 한국어 요일로 바꾸는 방법을 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="import datetime 하고 datetime.now()를 쓰면 오류가 나요. 모듈(datetime) 안에 같은 이름의 도구(datetime)가 또 있기 때문이에요. from datetime import datetime으로 꺼내거나 datetime.datetime.now()로 씁니다.",
    talk=[
        dict(who="x3", mood="think", text="(…?) 3월 28일에 10일을 더하면 4월 7일 맞죠?"),
        dict(who="asst", mood="report", text="맞아요. 3월이 31일까지라는 걸 datetime이 알아서 챙겨요. 손으로는 여기서 자주 틀려요."),
    ],
)

def flow(ns, out):
    e = ns["event"]
    return dict(inp=["2026-03-28", "+ 10일"], does="date + timedelta", out=[str(e), f"{ns['d_day'].days}일 남음"],
                caps=["날짜 하나와 '기간'(timedelta)을 줘요.",
                      "datetime이 달의 길이와 윤년을 따져 더하고 빼요.",
                      f"10일 뒤는 {e}. 크리스마스까지 {ns['d_day'].days}일이에요."])
