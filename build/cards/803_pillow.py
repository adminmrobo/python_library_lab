CARD = dict(
    id="pillow", part=8, order=3, lib="Pillow (PIL)", pip="pip install Pillow", colab="기본 설치됨",
    title="사진 열고, 줄이고, 흑백으로",
    role="그림 파일을 열고 크기·색·방향을 바꾸고 글자를 얹어 저장한다. 그림을 숫자 표로 바꾸는 입구이기도 하다.",
    life="사진 편집 앱의 기본 메뉴",
    why="상품 사진 500장을 같은 크기로 줄이는 일을 손으로 하면 하루가 가요. Pillow는 반복 편집을 코드로 합니다.",
    code='''from PIL import Image, ImageDraw
import numpy as np

img = Image.new("RGB", (120, 80), "white")          # 가로 120, 세로 80 흰 그림
d = ImageDraw.Draw(img)
d.rectangle([10, 10, 60, 70], fill=(200, 40, 40))     # 빨간 사각형
d.ellipse([70, 20, 110, 60], fill=(30, 110, 60))      # 초록 원

small = img.resize((60, 40))                          # 반으로 줄이기
gray = img.convert("L")                               # 흑백

print("원래 크기:", img.size, "| 줄인 크기:", small.size)
arr = np.array(img)
print("숫자 표 모양:", arr.shape, "(세로, 가로, 색 3개)")
print("(20, 20) 점의 색:", arr[20, 20], "| 흑백 값:", np.array(gray)[20, 20])

import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(5, 1.8))
ax[0].imshow(img); ax[0].set_title("RGB"); ax[1].imshow(gray, cmap="gray"); ax[1].set_title("L (gray)")
for a in ax: a.axis("off")
plt.show()''',
    prompts=[
        ("코드 만들기", "Pillow로 폴더 안의 jpg 사진을 모두 가로 800px로 줄이고(비율 유지) 흑백 사본을 함께 저장하는 코드를 써 줘. 원본은 덮어쓰지 않게 다른 폴더에 저장해 줘."),
        ("결과 읽기", "그림을 NumPy 배열로 바꿨더니 모양이 (80, 120, 3)이야. 세 숫자가 각각 무엇인지, 점 하나의 [200 40 40]은 무슨 색인지 설명해 줘.\n[출력 붙여 넣기]"),
    ],
    trap="Image.size는 (가로, 세로)인데, NumPy 배열 모양은 (세로, 가로, 색)이라 순서가 반대예요. 이 둘을 섞으면 사진이 눕거나 잘립니다.",
    talk=[
        dict(who="x2", mood="think", text="사진이 진짜 숫자 표예요?"),
        dict(who="sia", mood="explain", text="네. (20, 20) 점은 [200 40 40]. 빨강이 세고 초록·파랑이 약하니 빨간색이에요. 흑백으로 바꾸면 숫자 하나가 돼요."),
    ],
)

def flow(ns, out):
    return dict(inp=["120×80 그림"], does="resize · convert('L') · np.array", out=[f"줄임 {ns['small'].size}", f"표 모양 {ns['arr'].shape}"],
                caps=["가로 120, 세로 80짜리 그림을 줘요.",
                      "Pillow가 크기를 줄이고, 흑백으로 바꾸고, 숫자 표로 내보내요.",
                      f"그림은 {ns['arr'].shape} 모양의 숫자 표예요. 점마다 빨강·초록·파랑 세기 0~255가 들어 있어요."])
