CARD = dict(
    id="streamlit", part=9, order=3, lib="Streamlit", pip="pip install streamlit", colab="내 PC에서 (streamlit run app.py)",
    title="버튼·슬라이더가 있는 화면 만들기",
    role="파이썬 몇 줄로 슬라이더·버튼·표·그래프가 있는 웹 화면을 만든다. 코드를 모르는 동료도 써 볼 수 있다.",
    life="계산기에 손잡이를 달아 주기",
    why="API는 프로그램끼리 쓰는 문이에요. 사람이 직접 숫자를 바꿔 보며 결과를 보려면 화면이 필요하고, Streamlit이 가장 빨리 만듭니다.",
    run="pc",
    code='''# app.py 로 저장하고, 내 PC 터미널에서:  streamlit run app.py
APP = """
import streamlit as st
st.title("Ad budget simulator")
ad = st.slider("Ad budget (million)", 1, 10, 3)
pred = 4.2 * ad + 7.4                 # 7부 직선 모델
st.metric("Predicted sales", round(pred, 1))
"""
open("app.py", "w").write(APP)

# 화면 없이 시험해 보기 (Streamlit 내장 시험 도구)
from streamlit.testing.v1 import AppTest
at = AppTest.from_file("app.py").run()
print("제목:", at.title[0].value)
print("슬라이더 기본값:", at.slider[0].value, "→ 예측:", at.metric[0].value)
at.slider[0].set_value(8).run()          # 슬라이더를 8로 옮긴 것처럼
print("슬라이더 8 → 예측:", at.metric[0].value)''',
    note="Streamlit 화면은 Colab 셀 안에 뜨지 않아요. 이 페이지는 Streamlit의 시험 도구(AppTest)로 화면 없이 실행한 결과를 보여 줍니다.",
    prompts=[
        ("코드 만들기", "Streamlit으로 광고비 슬라이더를 움직이면 예측 매출(4.2×광고비+7.4)이 바뀌는 app.py를 써 줘. 내 PC에서 설치하고 실행하는 명령을 순서대로 알려 줘."),
        ("결과 읽기", "Streamlit 앱을 회사 동료에게 공유하는 방법(같은 네트워크, Streamlit Community Cloud 등)과 각각의 주의점(데이터 보안)을 알려 줘."),
    ],
    trap="Streamlit은 슬라이더를 움직일 때마다 app.py를 위에서부터 다시 실행해요. 무거운 데이터 읽기를 매번 하지 않게 @st.cache_data를 씁니다. 원본 자료의 대시보드 쪽(Dash, Panel, Voilà, Gradio)도 같은 일을 하는 다른 도구예요.",
    talk=[
        dict(who="x3", mood="joy", text="(반짝) 이걸로 7부 예측을 동료한테 보여 줄 수 있어요!"),
        dict(who="sia", mood="guide", text="네. 단, 화면은 내 PC에서 streamlit run으로 켜요. Colab 셀 안에는 안 떠요."),
    ],
)

def flow(ns, out):
    rows = out.splitlines()
    return dict(inp=["슬라이더 3 → 8"], does="app.py 다시 실행", out=[rows[1].split("→")[-1].strip(), rows[2].split("→")[-1].strip()],
                caps=["사람이 화면의 슬라이더를 움직여요.",
                      "Streamlit이 app.py를 처음부터 다시 실행하며 새 값으로 계산해요.",
                      f"광고비 3이면 {rows[1].split(':')[-1].strip()}, 8이면 {rows[2].split(':')[-1].strip()}. 7부 직선 모델이 화면 손잡이를 얻었어요."])
