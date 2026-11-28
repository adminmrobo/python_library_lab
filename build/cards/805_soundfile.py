CARD = dict(
    id="soundfile", part=8, order=5, lib="soundfile", pip="pip install soundfile", colab="대개 설치됨 (없으면 !pip install soundfile)",
    title="소리를 숫자로 읽고 쓰기",
    role="WAV 같은 소리 파일을 숫자 배열로 읽고, 숫자 배열을 소리 파일로 저장한다.",
    life="소리를 그래프로 받아 적는 녹음기",
    why="음성 인식·소음 감지 모델은 모두 '소리 숫자'를 입력으로 받아요. 그 숫자를 꺼내고 넣는 문이 soundfile입니다.",
    code='''import numpy as np
import soundfile as sf
import matplotlib.pyplot as plt

sr = 8000                                   # 1초에 8000번 높낮이를 잰다
t = np.arange(0, 0.5, 1 / sr)               # 0.5초
tone = 0.4 * np.sin(2 * np.pi * 440 * t)    # 440Hz '라' 음
sf.write("la.wav", tone, sr)                # 숫자 → 소리 파일

data, rate = sf.read("la.wav")              # 소리 파일 → 숫자
print("숫자 개수:", len(data), "| 1초당:", rate, "| 길이:", len(data) / rate, "초")
print("앞의 숫자 5개:", data[:5].round(3))

plt.figure(figsize=(6, 1.8))
plt.plot(t[:80] * 1000, data[:80])
plt.title("First 10 ms of 440 Hz tone"); plt.xlabel("ms")
plt.show()''',
    note="Colab에서 소리를 들어 보려면 from IPython.display import Audio; Audio('la.wav')를 실행하세요.",
    prompts=[
        ("코드 만들기", "numpy로 440Hz 소리를 0.5초 만들어 soundfile로 la.wav에 저장하고, 다시 읽어 처음 10밀리초 파형을 matplotlib으로 그리는 코드를 써 줘. Colab에서 소리를 들어 보는 방법도 넣어 줘."),
        ("결과 읽기", "출력의 '1초당 8000'이 무슨 뜻인지(표본화), 사람 목소리를 녹음할 때는 보통 몇으로 하는지 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="원본 자료는 소리 도구로 librosa·torchaudio·Whisper도 소개해요. 최근 torchaudio는 파일 읽기에 torchcodec을 따로 요구하고, pydub은 Python 3.13에서 audioop-lts를 더 깔아야 해요. 소리 도구는 버전 궁합을 꼭 확인하세요.",
    talk=[
        dict(who="x3", mood="joy", text="(반짝) 숫자로 노래를 만들 수 있어요?"),
        dict(who="sia", mood="smile", text="네, 이게 '라' 음이에요. 숫자 4000개가 0.5초짜리 소리가 됐어요."),
    ],
)

def flow(ns, out):
    return dict(inp=["440Hz 사인파 숫자"], does="sf.write ↔ sf.read", out=[f"숫자 {len(ns['data'])}개", f"{len(ns['data'])/ns['rate']}초"],
                caps=["1초에 8000번 잰 높낮이 숫자를 만들어 줘요.",
                      "soundfile이 숫자를 WAV 파일로 저장하고, 다시 숫자로 읽어요.",
                      f"숫자 {len(ns['data'])}개가 {len(ns['data'])/ns['rate']}초 소리예요. 그래프의 물결이 바로 '라' 음이에요."])
