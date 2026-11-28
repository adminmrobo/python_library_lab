CARD = dict(
    id="random", part=1, order=2, lib="random", pip="표준 라이브러리", colab="설치 필요 없음",
    title="제비뽑기와 주사위",
    role="무작위로 고르고, 섞고, 뽑는다. 추첨, 표본 뽑기, 연습용 가짜 데이터 만들기에 쓴다.",
    life="추첨함과 주사위",
    why="사람이 고르면 마음이 들어가요. 공정한 추첨이나 시험용 데이터는 무작위가 필요합니다.",
    code='''import random

random.seed(7)   # 씨앗 번호를 정하면 누가 실행해도 같은 결과가 나온다

members = ["민지", "서준", "하린", "도윤", "지아", "시우"]
print("주사위:", random.randint(1, 6))
print("오늘 청소 당번:", random.choice(members))
print("경품 당첨 3명:", random.sample(members, 3))

random.shuffle(members)   # 목록 자체를 섞는다 (돌려주는 값은 없음)
print("발표 순서:", members)''',
    prompts=[
        ("코드 만들기", "파이썬 random으로 회원 6명 중 경품 당첨자 3명을 겹치지 않게 뽑고, 발표 순서를 섞는 코드를 써 줘. 매번 같은 결과가 나오도록 seed도 넣고, seed가 무엇인지 주석으로 설명해 줘."),
        ("결과 읽기", "random.choice, random.sample, random.shuffle의 차이를 이 출력으로 설명해 줘. 특히 shuffle을 print 안에 넣으면 왜 None이 나오는지도 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="print(random.shuffle(members))라고 쓰면 None이 나와요. shuffle은 목록을 '그 자리에서' 섞고 아무것도 돌려주지 않습니다. 섞은 뒤 members를 따로 출력하세요.",
    talk=[
        dict(who="x2", mood="think", text="seed(7)은 왜 넣어요? 무작위인데 결과가 같으면 이상하잖아요."),
        dict(who="asst", mood="report", text="수업이나 보고서에서는 '다시 해도 같은 결과'가 필요해서요. 진짜 추첨 때는 seed를 빼면 돼요."),
    ],
)

def flow(ns, out):
    lines = out.splitlines()
    win = lines[2].split(":", 1)[1].strip()
    return dict(inp=["회원 6명 명단", "seed 7"], does="choice · sample · shuffle", out=[win, "섞인 발표 순서"],
                caps=["명단과 씨앗 번호(seed)를 줘요. 씨앗이 같으면 '무작위'도 똑같이 되풀이돼요.",
                      "random이 한 명 고르기(choice), 여러 명 겹치지 않게 뽑기(sample), 섞기(shuffle)를 해요.",
                      f"당첨자는 {win}. 이 페이지와 같은 seed를 쓰면 여러분 화면에도 같은 이름이 나와요."])
