CARD = dict(
    id="sys", part=3, order=2, lib="sys · platform", pip="표준 라이브러리", colab="설치 필요 없음",
    title="지금 어떤 파이썬에서 돌고 있나",
    role="파이썬 버전, 운영체제, 실행 중인 파이썬 위치를 알려 준다. 오류를 물어볼 때 맨 먼저 확인할 정보다.",
    life="자동차 계기판",
    why="같은 코드가 내 PC에선 되고 Colab에선 안 될 때, 원인의 절반은 버전·환경 차이예요. 확인부터 해야 질문도 정확해집니다.",
    code='''import sys, platform

print("파이썬 버전:", platform.python_version())
print("운영체제:", platform.system())
print("버전이 3.10 이상인가?", sys.version_info >= (3, 10))
print("실행 중인 파이썬 위치:", sys.executable)
print("라이브러리를 찾는 곳 수:", len(sys.path))''',
    note="출력 숫자는 실행하는 컴퓨터마다 달라요. 이 페이지는 리눅스의 파이썬 3.13으로 실행했고, Colab은 보통 3.12 안팎입니다.",
    prompts=[
        ("코드 만들기", "파이썬에서 지금 실행 중인 파이썬 버전, 운영체제, 파이썬 실행 파일 위치를 출력하는 코드를 써 줘. 오류를 질문할 때 함께 붙여 넣기 좋은 모양으로 정리해 줘."),
        ("결과 읽기", "아래는 내 환경 정보와 오류 메시지야. 버전·환경 때문에 생긴 문제일 가능성이 있는지 판단해 줘.\n[환경 출력]\n[오류 메시지]"),
    ],
    trap="AI에게 오류를 물을 때 오류 문구만 붙이면 엉뚱한 답이 오기 쉬워요. 파이썬 버전과 운영체제, 라이브러리 버전을 함께 주면 답이 훨씬 정확해집니다.",
    talk=[
        dict(who="x1", mood="think", text="이걸 왜 알아야 해요?"),
        dict(who="asst", mood="smile", text="'내 컴퓨터에선 되는데요'를 풀 열쇠라서요. 진찰 전에 체온부터 재는 것과 같아요."),
    ],
)

def flow(ns, out):
    import platform
    v = out.splitlines()[0].split(":", 1)[1].strip()
    return dict(inp=["(입력 없음)"], does="python_version · system · executable", out=[f"Python {v}", out.splitlines()[1].split(":",1)[1].strip()],
                caps=["따로 넣을 것은 없어요. 지금 실행 중인 환경에 물어봐요.",
                      "sys와 platform이 버전, 운영체제, 실행 파일 위치를 읽어 와요.",
                      f"이 페이지를 만든 환경은 Python {v}. 여러분 화면의 숫자와 다를 수 있어요."])
