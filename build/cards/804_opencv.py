CARD = dict(
    id="opencv", part=8, order=4, lib="OpenCV (cv2)", pip="pip install opencv-python", colab="기본 설치됨",
    title="그림에서 윤곽선과 모양 찾기",
    role="그림의 경계(윤곽선)를 찾고, 물체 개수를 세고, 카메라 영상을 처리하는 컴퓨터 비전 도구 모음이다.",
    life="불량품을 찾는 검사원의 눈",
    why="크기·색 바꾸기는 Pillow로 충분해요. '사진 속 물체가 몇 개, 어디에 있나'처럼 모양을 찾는 일은 OpenCV가 강합니다.",
    code='''import cv2
import numpy as np
import matplotlib.pyplot as plt

img = np.zeros((120, 200), dtype=np.uint8)          # 검은 판 (흑백)
cv2.circle(img, (50, 60), 30, 255, -1)                # 흰 원 (부품 1)
cv2.rectangle(img, (110, 30), (170, 90), 255, -1)    # 흰 사각형 (부품 2)
cv2.circle(img, (185, 20), 6, 255, -1)                # 작은 점 (먼지?)

edges = cv2.Canny(img, 100, 200)                      # 윤곽선만 남기기
contours, _ = cv2.findContours(img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
areas = sorted(int(cv2.contourArea(c)) for c in contours)
print("찾은 물체 수:", len(contours))
print("넓이(작은 순):", areas)
print("넓이 500 이상만 부품으로 보면:", sum(a >= 500 for a in areas), "개")

fig, ax = plt.subplots(1, 2, figsize=(6, 1.9))
ax[0].imshow(img, cmap="gray"); ax[0].set_title("input")
ax[1].imshow(edges, cmap="gray"); ax[1].set_title("Canny edges")
for a in ax: a.axis("off")
plt.show()''',
    prompts=[
        ("코드 만들기", "OpenCV로 흑백 그림에서 윤곽선을 찾고 물체 개수와 넓이를 세는 코드를 써 줘. 넓이가 작은 것은 먼지로 보고 빼는 기준도 넣어 줘. Colab에서는 cv2.imshow 대신 matplotlib으로 보여 줘."),
        ("결과 읽기", "물체 수는 3개인데 부품은 2개로 셌어. 넓이 기준 500을 어떻게 정해야 하는지, 기준을 잘못 정하면 어떤 일이 생기는지 알려 줘.\n[출력 붙여 넣기]"),
    ],
    trap="Colab에서 cv2.imshow를 쓰면 화면이 멈추거나 오류가 나요. matplotlib의 imshow나 google.colab.patches의 cv2_imshow를 씁니다. 그리고 OpenCV는 색 순서가 RGB가 아니라 BGR이라, 컬러 사진을 그대로 matplotlib에 넣으면 빨강·파랑이 바뀌어 보여요.",
    talk=[
        dict(who="x1", mood="think", text="작은 점도 물체로 셌어요."),
        dict(who="sia", mood="firm", text="네, 컴퓨터는 '먼지'와 '부품'을 모르니까요. 넓이 기준은 사람이 정하고, 그 기준이 맞는지도 사람이 확인해요."),
        dict(who="fly", mood="magnify", text="기준 500은 어디서 나왔어? 진짜 부품 사진으로 확인했어?"),
    ],
)

def flow(ns, out):
    return dict(inp=["흑백 그림 (원·사각형·점)"], does="Canny · findContours", out=[f"물체 {len(ns['contours'])}개", f"부품 {sum(a >= 500 for a in ns['areas'])}개"],
                caps=["흰 모양 세 개가 있는 그림을 줘요.",
                      "OpenCV가 밝기가 확 바뀌는 경계를 따라 윤곽선을 찾고, 덩어리마다 넓이를 재요.",
                      f"물체는 {len(ns['contours'])}개, 넓이 500 이상인 부품은 {sum(a >= 500 for a in ns['areas'])}개. 기준은 사람이 정한 거예요."])
