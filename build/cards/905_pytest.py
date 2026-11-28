CARD = dict(
    id="pytest", part=9, order=5, lib="pytest", pip="pip install pytest", colab="기본 설치됨",
    title="고장 났는지 자동으로 시험하기",
    role="'이 입력이면 이 결과가 나와야 한다'를 시험 함수로 적어 두고, 코드를 고칠 때마다 한 번에 확인한다.",
    life="출고 전 품질 검사표",
    why="한 곳을 고치면 다른 곳이 몰래 고장 나곤 해요. 시험을 적어 두면 명령 한 줄로 전부 다시 확인합니다.",
    code='''import re, pytest

TEST = """
import pytest

def total(qty, price):
    return qty * price

def test_total():
    assert total(3, 4500) == 13500

def test_float_bad():
    assert 0.1 + 0.2 == 0.3                    # 일부러 틀리게 쓴 시험

def test_float_good():
    assert 0.1 + 0.2 == pytest.approx(0.3)     # 거의 같은가로 비교
"""
open("test_cafe.py", "w").write(TEST)

# Colab 셀이면 !pytest -q test_cafe.py 한 줄과 같다
import subprocess, sys
r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_cafe.py"],
                   capture_output=True, text=True)
print(re.sub(r" in [0-9.]+s", "", r.stdout).strip())   # 걸린 시간 표시는 지운다
print("종료 코드:", r.returncode, "(0이면 모두 통과)")''',
    prompts=[
        ("코드 만들기", "합계 함수 total(qty, price)에 대한 pytest 시험 파일을 써 줘. 정상 값, 수량 0, 음수 수량, 소수 가격 경우를 넣고, 소수 비교는 pytest.approx를 써 줘. 실행 명령도 알려 줘."),
        ("결과 읽기", "pytest 결과에서 F와 . 기호, 'assert (0.1 + 0.2) == 0.3' 줄이 각각 무슨 뜻인지 설명하고, 고쳐야 할 것이 코드인지 시험인지 판단해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="시험이 실패했다고 항상 코드가 틀린 건 아니에요. 이번 예처럼 시험 자체가 틀릴 수도 있어요(9부 AI 판단 코너). AI가 써 준 시험이 실패하면, 시험의 기대값이 맞는지부터 확인하세요.",
    talk=[
        dict(who="x2", mood="shock", text="0.1 + 0.2가 0.3이 아니라고요?"),
        dict(who="sia", mood="explain", text="컴퓨터는 0.1을 2진수로 아주 조금 어긋나게 저장해요. 그래서 소수는 '거의 같은가'로 비교해요."),
        dict(who="doc", mood="think", text="좋은 시험은 통과하는 시험이 아니라, 틀렸을 때 확실히 알려 주는 시험이에요."),
    ],
)

import re as _re
def flow(ns, out):
    m = _re.search(r"(\d+) failed, (\d+) passed", out)
    f, p = (m.group(1), m.group(2)) if m else ("?", "?")
    return dict(inp=["시험 함수 3개"], does="pytest 실행", out=[f"통과 {p}", f"실패 {f}"],
                caps=["'이 입력이면 이 결과'를 적은 시험 함수 세 개를 줘요.",
                      "pytest가 test_로 시작하는 함수를 모두 찾아 실행하고, assert가 틀리면 실패로 표시해요.",
                      f"{p}개 통과, {f}개 실패. 실패한 것은 소수를 ==로 비교한 '틀린 시험'이에요."])
