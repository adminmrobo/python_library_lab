CARD = dict(
    id="pandas", part=4, order=2, lib="pandas", pip="pip install pandas", colab="기본 설치됨",
    title="열 이름이 있는 표 다루기",
    role="엑셀처럼 열 이름이 있는 표(DataFrame)를 만들고, 거르고, 묶어서 합계를 낸다.",
    life="코드로 다루는 엑셀 시트",
    why="NumPy 배열에는 '이 숫자가 무슨 메뉴인지' 이름이 없어요. pandas는 열 이름을 붙여 '메뉴별 합계' 같은 질문을 바로 할 수 있게 합니다.",
    code='''import pandas as pd

df = pd.DataFrame({
    "day":  ["Mon", "Mon", "Tue", "Tue", "Wed"],
    "menu": ["Latte", "Tea", "Latte", "Latte", "Tea"],
    "qty":  [3, 2, 5, 1, 4],
})
df["sales"] = df["qty"] * 4000          # 새 열 만들기

print(df)
print("\\n라떼만:", df[df["menu"] == "Latte"]["qty"].sum(), "잔")
print("\\n메뉴별 합계\\n", df.groupby("menu")["sales"].sum())''',
    prompts=[
        ("코드 만들기", "pandas로 요일·메뉴·수량 표를 만들고, 매출 열을 추가한 뒤, 라떼만 걸러 수량 합계와 메뉴별 매출 합계를 구하는 코드를 써 줘. 엑셀로 치면 어떤 기능인지 주석으로 달아 줘."),
        ("결과 읽기", "groupby 결과를 엑셀 피벗 테이블과 비교해서 설명해 주고, 맨 왼쪽의 0, 1, 2… 숫자(인덱스)가 무엇인지 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="df[df['menu'] == 'Latte'] 에서 대괄호가 두 겹이에요. 안쪽은 '줄마다 맞나 틀리나' 목록, 바깥은 '맞는 줄만 꺼내기'예요. 'latte'처럼 대소문자가 다르면 0줄이 나옵니다.",
    talk=[
        dict(who="x3", mood="think", text="(…) 엑셀 필터랑 피벗을 코드로 하는 거예요?"),
        dict(who="moa", mood="smile", text="딱 그거예요! 연구실의 '보면서 배우는 pandas' 페이지에 명령어 72개가 움직이는 그림으로 있어요."),
    ],
)

def flow(ns, out):
    g = ns["df"].groupby("menu")["sales"].sum()
    return dict(inp=["5줄 표 (day, menu, qty)"], does="새 열 · 거르기 · groupby", out=[f"Latte {g['Latte']:,}", f"Tea {g['Tea']:,}"],
                caps=["요일·메뉴·수량이 든 표를 줘요. 열마다 이름이 있어요.",
                      "pandas가 매출 열을 만들고, 메뉴끼리 묶어(groupby) 더해요.",
                      f"라떼 매출 {g['Latte']:,}원, 차 매출 {g['Tea']:,}원. 엑셀 피벗 테이블과 같은 결과예요."])
