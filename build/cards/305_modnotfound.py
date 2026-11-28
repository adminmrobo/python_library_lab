CARD = dict(
    id="modnotfound", part=3, order=5, lib="ModuleNotFoundError", pip="오류 읽기", colab="설치 필요 없음",
    title="가장 흔한 오류 읽고 고치기",
    role="'그런 모듈 없음' 오류가 났을 때 원인을 세 갈래(철자, 미설치, 다른 파이썬)로 나눠 확인한다.",
    life="'없는 번호입니다' 안내 음성",
    why="입문자가 가장 처음, 가장 자주 만나는 오류예요. 오류 문구를 읽는 순서만 알면 대부분 1분 안에 풀립니다.",
    code='''import sys

for name in ["customlcikten", "customtkinter", "math"]:
    try:
        __import__(name)
        print(f"{name}: 불러오기 성공")
    except ModuleNotFoundError as e:
        print(f"{name}: {type(e).__name__} → {e}")

# 확인 순서
print("① 철자 확인 (원본 자료에도 'customlcikten' 오타가 있었어요)")
print("② 설치 확인 → pip install customtkinter")
print("③ 같은 파이썬인지 확인 →", sys.executable)''',
    prompts=[
        ("코드 만들기", "ModuleNotFoundError가 났을 때 철자, 설치 여부, 실행 중인 파이썬 위치를 차례로 확인하는 진단 코드를 써 줘."),
        ("결과 읽기", "아래 오류 메시지를 한 줄씩 한국어로 풀어 주고, 내가 확인할 순서를 알려 줘. 추측으로 처음 보는 꾸러미 이름을 설치하라고 하지는 말아 줘.\n[오류 메시지 붙여 넣기]"),
    ],
    trap="AI가 알려 준 이름으로 바로 pip install 하지 마세요. 철자가 비슷한 가짜 꾸러미가 있을 수 있어요. pypi.org에서 공식 저장소 링크와 최근 업데이트 날짜를 먼저 확인합니다.",
    talk=[
        dict(who="x2", mood="shock", text="customtkinter는 설치했는데도 안 돼요!"),
        dict(who="asst", mood="report", text="출력을 보면 이 환경에도 customtkinter가 없어요. 설치한 곳과 실행하는 곳이 같은지 ③번으로 확인해요."),
        dict(who="fly", mood="magnify", text="오류 문구 마지막 따옴표 안 이름부터 읽어. 거기 답이 있어."),
    ],
)

def flow(ns, out):
    first = out.splitlines()[0]
    return dict(inp=["customlcikten (오타)", "customtkinter", "math"], does="__import__ + try/except", out=[first.split("→")[-1].strip()[:40], "math: 성공"],
                caps=["불러올 이름 세 개를 줘요. 하나는 원본 자료의 오타 그대로예요.",
                      "파이썬이 설치된 곳(sys.path)을 뒤져 같은 이름의 꾸러미를 찾아요.",
                      "못 찾으면 ModuleNotFoundError와 함께 찾던 이름을 따옴표 안에 알려 줘요."])
