CARD = dict(
    id="sqlite3", part=6, order=3, lib="sqlite3", pip="표준 라이브러리", colab="설치 필요 없음",
    title="파일 하나짜리 데이터베이스",
    role="설치 없이 파일 하나로 된 데이터베이스를 만들어 SQL로 넣고, 찾고, 합계를 낸다.",
    life="자물쇠 달린 장부 금고",
    why="CSV는 날마다 이어 쓰면 커지고 찾기 느려져요. 데이터베이스는 조건 검색과 합계를 빠르고 안전하게 합니다.",
    code='''import sqlite3

con = sqlite3.connect("cafe.db")            # 파일이 없으면 새로 만든다
con.execute("CREATE TABLE IF NOT EXISTS sales(day TEXT, menu TEXT, qty INT)")
con.executemany("INSERT INTO sales VALUES (?, ?, ?)", [
    ("Mon", "Latte", 3), ("Mon", "Tea", 2), ("Tue", "Latte", 5)])
con.commit()                                # 저장 확정

for row in con.execute("SELECT menu, SUM(qty) FROM sales GROUP BY menu"):
    print(row)
print("라떼 판매일:", con.execute("SELECT day FROM sales WHERE menu = ?", ("Latte",)).fetchall())
con.close()''',
    prompts=[
        ("코드 만들기", "파이썬 sqlite3로 cafe.db 파일에 sales 표를 만들고, 판매 기록을 넣고, 메뉴별 합계를 SQL로 구하는 코드를 써 줘. 값은 ?로 넣는 방식(SQL 주입 방지)을 쓰고 그 이유도 설명해 줘."),
        ("결과 읽기", "SQL의 SELECT, WHERE, GROUP BY를 엑셀 기능(필터, 피벗)과 짝지어 설명해 줘."),
    ],
    trap="f-string으로 SQL에 값을 끼워 넣지 마세요(f\"... WHERE menu = '{x}'\"). 이상한 입력 하나로 표가 지워질 수 있어요. 값은 꼭 ? 자리로 넘깁니다. commit()을 빼면 저장되지 않는 것도 흔한 실수예요.",
    talk=[
        dict(who="x2", mood="think", text="SQL은 또 다른 언어예요?"),
        dict(who="moa", mood="report", text="네, 데이터베이스와 대화하는 말이에요. SELECT·WHERE·GROUP BY 세 단어로 대부분을 해요. 연구실 데이터베이스 페이지와도 이어져요."),
    ],
)

def flow(ns, out):
    rows = [l for l in out.splitlines() if l.startswith("(")]
    return dict(inp=["판매 기록 3줄"], does="CREATE · INSERT · SELECT … GROUP BY", out=rows,
                caps=["판매 기록을 줘요.",
                      "sqlite3가 cafe.db 파일 안 표에 기록을 넣고, SQL 질문에 답해요.",
                      "메뉴별 합계가 (메뉴, 합계) 모양 튜플로 나왔어요. 파일이라 내일 다시 열어도 남아 있어요."])
