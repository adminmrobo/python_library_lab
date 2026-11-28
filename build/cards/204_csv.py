CARD = dict(
    id="csv", part=2, order=4, lib="csv", pip="표준 라이브러리", colab="설치 필요 없음",
    title="엑셀로 열리는 표 파일 (CSV)",
    role="쉼표로 값을 나눈 표 파일을 줄 단위로 쓰고 읽는다. 엑셀·구글 시트와 주고받기 좋다.",
    life="줄이 그어진 장부 한 장",
    why="pandas 없이도 간단한 표는 저장·읽기가 돼요. 쉼표가 든 값, 줄바꿈 같은 까다로운 경우도 csv가 알아서 처리합니다.",
    code='''import csv

rows = [["menu", "price", "memo"],
        ["Latte", 4500, "milk, hot"],     # 값 안에 쉼표가 있다
        ["Tea", 3500, "green"]]

with open("menu.csv", "w", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerows(rows)

with open("menu.csv", encoding="utf-8-sig") as f:
    print(f.read())                   # 파일에 실제로 적힌 글자
    f.seek(0)                         # 처음으로 되감기
    for row in csv.DictReader(f):     # 첫 줄을 열 이름으로 쓴다
        print(row["menu"], "→", row["price"], "| 자료형:", type(row["price"]).__name__)''',
    prompts=[
        ("코드 만들기", "파이썬 csv로 메뉴·가격·메모 표를 menu.csv로 저장하고 DictReader로 다시 읽는 코드를 써 줘. 엑셀에서 한글이 깨지지 않게 utf-8-sig로 저장해 줘."),
        ("결과 읽기", "CSV로 읽은 가격이 왜 숫자가 아니라 글자(str)인지, 합계를 내려면 어떻게 바꿔야 하는지 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="CSV에서 읽은 값은 숫자처럼 보여도 전부 글자(str)예요. '4500' + '3500'은 '45003500'이 됩니다. 계산 전에 int()나 float()로 바꾸세요.",
    talk=[
        dict(who="x1", mood="think", text="'milk, hot'에 쉼표가 있는데 값이 쪼개지지 않아요?"),
        dict(who="asst", mood="smile", text="csv가 그 값을 따옴표로 감싸서 저장해 줘요. 출력의 \"milk, hot\"을 보세요."),
    ],
)

def flow(ns, out):
    return dict(inp=["표 3줄 (쉼표 든 값 포함)"], does="writer · DictReader", out=["menu.csv", "price 자료형: str"],
                caps=["줄 목록으로 된 표를 줘요. 메모 값 하나에 쉼표가 들어 있어요.",
                      "csv가 쉼표 든 값은 따옴표로 감싸 저장하고, 읽을 때 첫 줄을 열 이름으로 써요.",
                      "다시 읽은 가격의 자료형은 str(글자). 계산하려면 숫자로 바꿔야 해요."])
