CARD = dict(
    id="bs4", part=6, order=2, lib="BeautifulSoup", pip="pip install beautifulsoup4", colab="기본 설치됨",
    title="웹페이지 글자에서 필요한 것만 골라내기",
    role="HTML 글자를 태그 나무로 읽어, 원하는 태그·이름표(class)의 글자만 뽑아낸다.",
    life="신문에서 가격표만 오려 내는 가위",
    why="requests로 받은 웹페이지는 태그가 뒤섞인 긴 글자예요. 사람 눈으로 찾던 '가격 자리'를 코드가 찾게 해 줍니다.",
    code='''from bs4 import BeautifulSoup

html = """
<div class="menu">
  <h2>Today</h2>
  <ul>
    <li><span class="name">Latte</span> <span class="price">4,500</span></li>
    <li><span class="name">Tea</span>   <span class="price">3,500</span></li>
  </ul>
</div>"""

soup = BeautifulSoup(html, "html.parser")
print("제목:", soup.find("h2").text)
for li in soup.find_all("li"):
    name  = li.find("span", class_="name").text
    price = int(li.find("span", class_="price").text.replace(",", ""))
    print(name, price)''',
    prompts=[
        ("코드 만들기", "BeautifulSoup으로 아래 HTML에서 메뉴 이름과 가격을 뽑아 숫자로 바꾸는 코드를 써 줘. 실제 사이트에 쓰기 전에 확인할 점(이용 약관, robots.txt, 요청 간격)도 주석으로 적어 줘.\n[HTML 붙여 넣기]"),
        ("결과 읽기", "브라우저 개발자 도구(F12)에서 가격이 들어 있는 태그와 class 이름을 찾는 방법을 순서대로 알려 줘."),
    ],
    trap="웹페이지는 예고 없이 모양이 바뀌어요. 어제 되던 class 이름이 오늘 사라지면 find가 None을 돌려주고 .text에서 오류가 나요(6부 AI 판단 코너). 그리고 사이트 이용 약관과 robots.txt를 먼저 확인하세요.",
    talk=[
        dict(who="x3", mood="think", text="(…?) class_에는 왜 밑줄이 붙어요?"),
        dict(who="moa", mood="smile", text="파이썬에서 class는 이미 쓰는 단어라서요. 겹치지 않게 밑줄을 붙인 거예요."),
    ],
)

def flow(ns, out):
    lines = out.splitlines()[1:]
    return dict(inp=["HTML 글자 (태그 섞임)"], does="find · find_all · class_", out=[l for l in lines],
                caps=["태그가 섞인 웹페이지 글자를 줘요.",
                      "BeautifulSoup이 태그를 나무 모양으로 읽고, 이름표(class)가 맞는 자리를 찾아요.",
                      "메뉴 이름과 가격만 깔끔하게 남았어요. 가격은 쉼표를 빼고 숫자로 바꿨어요."])
