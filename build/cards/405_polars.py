CARD = dict(
    id="polars", part=4, order=5, lib="Polars", pip="pip install polars", colab="대개 설치됨 (없으면 !pip install polars)",
    title="큰 표를 빠르게 (pandas의 친척)",
    role="pandas와 비슷한 표 도구인데, 여러 CPU를 함께 써서 큰 데이터를 빠르게 처리한다.",
    life="더 큰 엔진을 단 엑셀",
    why="표가 수백만 줄이 되면 pandas가 느려질 수 있어요. Polars는 처음부터 속도를 목표로 만든 표 도구입니다. 쓰는 모양은 조금 달라요.",
    code='''import polars as pl

df = pl.DataFrame({
    "menu": ["Latte", "Tea", "Latte", "Latte", "Tea"],
    "qty":  [3, 2, 5, 1, 4],
})

result = (
    df.group_by("menu")                       # pandas는 groupby, Polars는 group_by
      .agg(pl.col("qty").sum().alias("total"))
      .sort("menu")
)
print(result)''',
    prompts=[
        ("코드 만들기", "같은 메뉴별 수량 합계를 pandas와 Polars로 각각 구하는 코드를 나란히 써 줘. 두 라이브러리의 문법 차이를 표로 정리해 줘."),
        ("결과 읽기", "내 데이터가 몇 줄쯤일 때 pandas 대신 Polars를 고려하면 좋은지, 초보자가 둘 중 무엇부터 배우면 좋은지 의견과 이유를 알려 줘."),
    ],
    trap="pandas 코드를 그대로 Polars에 쓰면 안 돼요. groupby ↔ group_by처럼 이름이 조금씩 달라요. AI가 둘을 섞어 쓴 코드를 자주 내놓으니, 어느 라이브러리 코드인지 먼저 확인하세요.",
    talk=[
        dict(who="x2", mood="think", text="그럼 pandas 말고 Polars만 배우면 돼요?"),
        dict(who="moa", mood="guide", text="입문은 pandas가 자료와 예제가 훨씬 많아서 편해요. 표가 아주 커졌을 때 Polars를 떠올리면 돼요."),
        dict(who="robo", mood="wow", text="빠르다고? 삐빅! 마음에 든다!"),
    ],
)

def flow(ns, out):
    r = ns["result"].to_dict(as_series=False)
    pairs = dict(zip(r["menu"], r["total"]))
    return dict(inp=["5줄 표 (menu, qty)"], does="group_by · agg · sort", out=[f"Latte {pairs['Latte']}", f"Tea {pairs['Tea']}"],
                caps=["pandas 카드와 같은 모양의 표를 줘요.",
                      "Polars가 메뉴끼리 묶어 합계를 내는데, 큰 표에서는 여러 CPU를 함께 써요.",
                      f"결과는 pandas와 같아요: Latte {pairs['Latte']}잔, Tea {pairs['Tea']}잔. 표 위에 자료형 줄이 보이는 게 Polars 모양이에요."])
