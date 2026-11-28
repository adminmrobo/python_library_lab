CARD = dict(
    id="venv", part=3, order=4, lib="venv", pip="표준 라이브러리", colab="내 PC에서 권장",
    title="프로젝트마다 방 나누기 (가상환경)",
    role="프로젝트 폴더 안에 따로 쓰는 파이썬 방을 만들어, 라이브러리 버전이 서로 부딪히지 않게 한다.",
    life="프로젝트마다 다른 공구 상자",
    why="A 과제는 pandas 2, B 과제는 pandas 1이 필요할 때 한 곳에 깔면 둘 중 하나가 고장 나요. 방을 나누면 둘 다 돌아갑니다.",
    run="pc",
    code='''import subprocess, sys
from pathlib import Path

# 터미널에서 'python -m venv .venv' 를 친 것과 같다 (pip 없이 빠르게 만들기)
subprocess.run([sys.executable, "-m", "venv", "--without-pip", ".venv"], check=True)

env = Path(".venv")
print("만들어진 방:", env.exists())
print("방 안의 것:", sorted(p.name for p in env.iterdir()))
print("설정 파일 첫 줄:", (env / "pyvenv.cfg").read_text().splitlines()[0])

# 방에 들어가는 법 (터미널에서)
print("윈도:   .venv\\\\Scripts\\\\activate")
print("맥/리눅스: source .venv/bin/activate")''',
    note="Colab은 노트북마다 이미 따로 떨어진 환경이라 가상환경이 거의 필요 없어요. 내 PC에서 프로젝트를 여러 개 할 때 쓰세요.",
    prompts=[
        ("코드 만들기", "윈도 PC에서 프로젝트 폴더를 만들고 venv 가상환경을 만든 뒤, 활성화하고 pandas를 설치하고, requirements.txt로 저장하는 과정을 터미널 명령 순서대로 알려 줘. 각 명령이 무슨 일을 하는지 한 줄씩 설명해 줘."),
        ("결과 읽기", "가상환경을 활성화했는지 어떻게 확인할 수 있는지, VS Code에서 그 가상환경을 고르는 방법을 알려 줘."),
    ],
    trap="원본 자료의 마지막 쪽은 pip·venv·uv·pipx·Poetry를 나란히 소개해요. 처음에는 venv + pip 하나로 시작하고, 한 프로젝트 안에서 관리 도구를 섞지 마세요. 원본도 같은 경고를 합니다.",
    talk=[
        dict(who="x3", mood="shock", text="(…!) 방을 만들면 라이브러리를 또 깔아야 해요?"),
        dict(who="asst", mood="smile", text="네, 방마다 따로예요. 그래서 requirements.txt에 목록을 적어 두고 한 번에 설치해요."),
    ],
)

def flow(ns, out):
    return dict(inp=["프로젝트 폴더"], does="python -m venv .venv", out=[".venv 폴더", "pyvenv.cfg"],
                caps=["프로젝트 폴더에서 시작해요.",
                      "venv가 파이썬 실행 파일과 라이브러리 자리를 담은 '방'(.venv)을 만들어요.",
                      "방 안에 bin(또는 Scripts)·lib·설정 파일이 생겼어요. 활성화하면 이 방의 파이썬을 써요."])
