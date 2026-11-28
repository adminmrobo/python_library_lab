CARD = dict(
    id="pip", part=3, order=3, lib="pip · importlib.metadata", pip="파이썬과 함께 설치됨", colab="!pip install 이름",
    title="설치하고 버전 확인하기",
    role="pip로 라이브러리를 설치하고, 설치된 버전을 코드에서 확인한다.",
    life="앱 스토어와 '설정 > 앱 정보'",
    why="같은 라이브러리라도 버전마다 쓰는 법이 조금씩 달라요. 설치했는지, 몇 버전인지 확인할 줄 알아야 남의 코드를 따라 할 수 있습니다.",
    code='''# 설치는 이렇게 (Colab 셀이면 앞에 !, 내 PC 터미널이면 python -m pip)
#   !pip install requests
#   python -m pip install requests
#   python -m pip install "pandas==2.2.3"   ← 버전을 정해서 설치

from importlib.metadata import version, PackageNotFoundError

for name in ["numpy", "pandas", "requests", "no-such-lib"]:
    try:
        print(f"{name:12s} 설치됨, 버전 {version(name)}")
    except PackageNotFoundError:
        print(f"{name:12s} 설치되어 있지 않음 → pip install {name}")''',
    note="버전 숫자는 실행하는 컴퓨터마다 달라요. Colab에서 실행하면 Colab에 깔린 버전이 나옵니다.",
    prompts=[
        ("코드 만들기", "파이썬에서 numpy, pandas, requests가 설치되어 있는지와 버전을 확인하고, 없으면 설치 명령을 알려 주는 코드를 써 줘. Colab용(!pip)과 내 PC 터미널용(python -m pip) 설치 명령을 모두 적어 줘."),
        ("결과 읽기", "requirements.txt가 무엇인지, 이 버전 목록으로 requirements.txt를 만들고 다른 컴퓨터에서 똑같이 설치하는 방법을 초보자에게 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="'pip'라는 꾸러미 관리자는 표준 라이브러리가 아니라 파이썬 설치 때 함께 깔리는 도구예요(원본 자료는 이를 '외부 설치'로 분류했어요). 'pip install pip'는 설치가 아니라 업그레이드(python -m pip install -U pip) 용도입니다.",
    talk=[
        dict(who="x2", mood="think", text="그냥 pip install이랑 python -m pip install은 뭐가 달라요?"),
        dict(who="asst", mood="report", text="python -m pip는 '바로 이 파이썬에 설치해'라는 뜻이에요. 파이썬이 여러 개 깔린 PC에서 엉뚱한 곳에 설치되는 일을 막아 줘요."),
    ],
)

def flow(ns, out):
    lines = out.splitlines()
    return dict(inp=["확인할 이름 4개"], does="version() · PackageNotFoundError", out=[lines[0].split("설치됨,")[-1].strip(), "no-such-lib → 설치 안 됨"],
                caps=["확인하고 싶은 라이브러리 이름을 줘요. 일부러 없는 이름도 하나 넣었어요.",
                      "importlib.metadata가 설치 기록을 뒤져 버전을 찾고, 없으면 오류로 알려 줘요.",
                      "설치된 것은 버전이, 없는 것은 설치 명령이 나와요. 오류를 try/except로 받아 멈추지 않게 했어요."])
