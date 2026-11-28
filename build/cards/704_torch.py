CARD = dict(
    id="torch", part=7, order=4, lib="PyTorch", pip="pip install torch", colab="기본 설치됨",
    title="신경망의 재료: 텐서와 자동 미분",
    role="숫자 묶음(텐서)을 GPU에서도 계산하고, 결과가 각 숫자에 얼마나 민감한지(기울기)를 자동으로 구한다.",
    life="스스로 오답 방향을 알려 주는 계산기",
    why="신경망은 '조금 바꾸면 오차가 얼마나 줄까'를 수백만 번 계산해요. PyTorch는 그 기울기를 자동으로 구해 줘서 딥러닝의 바탕이 됩니다.",
    code='''import torch

w = torch.tensor(1.0, requires_grad=True)   # 고칠 숫자(가중치), 처음엔 1
x, y = torch.tensor(3.0), torch.tensor(9.0) # 입력 3 → 정답 9 (정답 w는 3)

for step in range(4):
    loss = (w * x - y) ** 2                  # 오차의 제곱
    loss.backward()                           # 기울기 자동 계산
    with torch.no_grad():
        w -= 0.05 * w.grad                    # 기울기 반대쪽으로 조금 이동
    print(f"{step+1}번째: 오차 {loss.item():6.2f} → w = {w.item():.3f}")
    w.grad.zero_()''',
    prompts=[
        ("코드 만들기", "PyTorch로 w*x가 정답 y에 가까워지도록 w를 경사하강법으로 4번 고치는 아주 작은 예제를 써 줘. requires_grad, backward, grad가 각각 무슨 일을 하는지 주석으로 설명해 줘."),
        ("결과 읽기", "이 출력에서 오차가 줄어드는 과정을 손계산으로 한 단계만 확인해 줘. 첫 단계에서 기울기가 왜 -36인지 미분으로 보여 줘.\n[출력 붙여 넣기]"),
    ],
    trap="w.grad.zero_()를 빼면 기울기가 단계마다 계속 더해져서 엉뚱하게 움직여요. PyTorch는 기울기를 '쌓는' 것이 기본이라 매번 0으로 지웁니다.",
    talk=[
        dict(who="x2", mood="shock", text="미분을 자동으로 해 준다고요?"),
        dict(who="sia", mood="explain", text="네. 첫 단계만 손으로 해 볼게요. 오차 (3w-9)²을 w로 미분하면 2·3·(3w-9). w=1이면 6×(-6) = -36. 학습률 0.05를 곱해 반대로 움직이면 1 + 0.05×36 = 2.8이에요."),
        dict(who="sia", mood="smile", text="출력 첫 줄과 같은지 확인해 보세요. 여기서 한 번 멈춰도 괜찮아요."),
    ],
)

def flow(ns, out):
    rows = out.splitlines()
    return dict(inp=["w = 1 (처음 값)", "입력 3, 정답 9"], does="backward → 기울기 → 고치기", out=[rows[0].split("→")[-1].strip(), rows[-1].split("→")[-1].strip()],
                caps=["고칠 숫자 w와 입력·정답을 줘요. 정답이 되려면 w가 3이어야 해요.",
                      "PyTorch가 오차를 w로 미분한 기울기를 자동으로 구하고, 반대 방향으로 조금 옮겨요.",
                      f"네 번 만에 {rows[-1].split('→')[-1].strip()}. 3에 가까워졌어요. 신경망 학습은 이걸 수백만 개의 w로 하는 거예요."])
