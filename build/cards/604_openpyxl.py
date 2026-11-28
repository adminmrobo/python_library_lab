CARD = dict(
    id="openpyxl", part=6, order=4, lib="openpyxl", pip="pip install openpyxl", colab="기본 설치됨",
    title="엑셀 파일 만들고 읽기",
    role="엑셀(.xlsx) 파일을 만들고, 셀에 값·수식·서식을 넣고, 기존 파일을 읽는다.",
    life="자동으로 채워지는 엑셀 보고서 양식",
    why="결과를 받는 동료는 대개 엑셀을 써요. 매주 같은 보고서를 손으로 옮기지 않고 코드가 채우게 합니다.",
    code='''from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

wb = Workbook()
ws = wb.active
ws.title = "Weekly"
ws.append(["menu", "qty", "price"])
for row in [["Latte", 36, 4500], ["Tea", 24, 3500]]:
    ws.append(row)
ws["D1"] = "sales"
ws["D2"] = "=B2*C2"                 # 엑셀 수식을 글자로 넣는다
ws["D3"] = "=B3*C3"
ws["A1"].font = Font(bold=True)
wb.save("report.xlsx")

wb2 = load_workbook("report.xlsx")
print("시트:", wb2.sheetnames)
print("D2 셀에 든 것:", wb2["Weekly"]["D2"].value)
print("줄 수:", wb2["Weekly"].max_row)''',
    prompts=[
        ("코드 만들기", "openpyxl로 주간 판매 보고서 report.xlsx를 만들고, 제목 줄 굵게, 매출 열은 엑셀 수식으로 채우는 코드를 써 줘. pandas의 to_excel과 openpyxl은 각각 언제 쓰면 좋은지도 비교해 줘."),
        ("결과 읽기", "openpyxl로 다시 읽었더니 D2 셀이 숫자가 아니라 '=B2*C2' 글자로 나와. 왜 그런지, 계산된 값을 읽으려면 어떻게 하는지 알려 줘."),
    ],
    trap="openpyxl은 수식을 계산하지 않아요. 파일을 엑셀로 한 번 열어 저장해야 계산값이 생깁니다. 그래서 읽으면 '=B2*C2' 글자가 그대로 나와요. 값이 필요하면 파이썬에서 직접 계산해 넣으세요.",
    talk=[
        dict(who="x1", mood="joy", text="(반짝) 매주 하는 엑셀 보고서, 이걸로 끝내도 돼요?"),
        dict(who="moa", mood="cheer", text="네! 대신 처음 한 번은 결과 파일을 엑셀로 열어 꼭 눈으로 확인해요."),
    ],
)

def flow(ns, out):
    return dict(inp=["메뉴·수량·가격 2줄"], does="Workbook · append · save", out=["report.xlsx", out.splitlines()[1].split(":",1)[1].strip()],
                caps=["보고서에 들어갈 표를 줘요.",
                      "openpyxl이 엑셀 파일을 만들고 셀마다 값과 수식을 넣어요.",
                      "다시 읽으면 D2에는 계산값이 아니라 수식 글자 '=B2*C2'가 들어 있어요. 계산은 엑셀이 열 때 해요."])
