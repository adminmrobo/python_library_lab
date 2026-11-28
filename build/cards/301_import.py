CARD = dict(
    id="import", part=3, order=1, lib="import", pip="파이썬 문법", colab="설치 필요 없음",
    title="불러오는 세 가지 모양",
    role="라이브러리를 이름 그대로, 별명으로, 필요한 도구만 골라서 불러온다.",
    life="공구함 통째로 / 별명 붙여서 / 드라이버 하나만",
    why="AI나 블로그 코드마다 import 모양이 달라서 처음엔 헷갈려요. 모양 세 가지만 알면 어떤 코드든 읽을 수 있습니다.",
    code='''# 모양 1: 이름 그대로 → 쓸 때 math.sqrt
import math
print("1)", math.sqrt(16))

# 모양 2: 별명 붙이기 → 긴 이름을 짧게 (np, pd, plt 가 이런 관례)
import statistics as st
print("2)", st.mean([2, 4, 9]))

# 모양 3: 필요한 것만 꺼내기 → 앞에 모듈 이름 없이 바로
from random import choice, seed
seed(1)
print("3)", choice(["Hot", "Ice"]))

# 무엇이 들어 있나 보기
print("math 안의 도구 일부:", [n for n in dir(math) if not n.startswith("_")][:6])''',
    prompts=[
        ("코드 만들기", "파이썬 import의 세 가지 모양(import x, import x as y, from x import z)을 math, statistics, random으로 각각 보여 주는 짧은 예제를 써 줘. 언제 어떤 모양을 쓰는 게 좋은지 주석으로 알려 줘."),
        ("결과 읽기", "인터넷에서 찾은 코드 맨 위에 import 줄이 10개 있어. 각 줄이 무슨 라이브러리를 어떤 별명으로 불러오는지 표로 정리해 주고, 설치가 필요한 것과 아닌 것을 구분해 줘.\n[import 줄 붙여 넣기]"),
    ],
    trap="from 모듈 import * 는 모든 도구를 이름 그대로 쏟아붓는 모양이에요. 내 변수 이름과 겹쳐도 경고가 없어서, 초보 때는 쓰지 않는 게 좋습니다.",
    talk=[
        dict(who="x3", mood="think", text="(…?) np, pd, plt 같은 이름은 누가 정했어요?"),
        dict(who="asst", mood="report", text="정해진 규칙은 아니고 모두가 쓰는 관례예요. 관례를 따르면 남의 코드를 읽기 쉬워져요."),
    ],
)

def flow(ns, out):
    return dict(inp=["import math", "import ... as st", "from random import choice"], does="불러오기", out=["math.sqrt(16)", "st.mean(...)", "choice(...)"],
                caps=["같은 공구함을 세 가지 방법으로 불러요.",
                      "파이썬이 공구함을 찾아 메모리에 올리고, 우리가 정한 이름표를 붙여요.",
                      "이름표에 따라 부르는 법이 달라져요: math.sqrt / st.mean / 그냥 choice."])
