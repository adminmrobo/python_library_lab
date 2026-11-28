CARD = dict(
    id="requests", part=6, order=1, lib="requests", pip="pip install requests", colab="기본 설치됨",
    title="웹에 요청 보내고 답 받기",
    role="웹 주소에 요청을 보내고, 돌아온 글자·JSON·상태 번호를 받아 온다. 공공데이터 API에도 쓴다.",
    life="웹 세상의 심부름꾼",
    why="브라우저 없이 코드로 웹페이지나 API 데이터를 받아 와야 매일 반복할 수 있어요.",
    code='''import json, threading, requests
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

# 연습용 '작은 서버'를 이 컴퓨터 안에 켠다 (실제로는 남의 서버 주소를 쓴다)
class Menu(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        size = q.get("size", ["M"])[0]
        body = json.dumps({"menu": "Latte", "size": size, "price": 5000 if size == "L" else 4500})
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body.encode())
    def log_message(self, *args):
        pass                                   # 서버 기록은 숨긴다

server = HTTPServer(("127.0.0.1", 0), Menu)    # 0 = 빈 번호를 알아서 고른다
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/menu"

r = requests.get(url, params={"date": "2026-03-28", "size": "L"}, timeout=5)
print("보낸 주소:", r.url.split("/menu")[-1])  # 조건이 ?date=…&size=… 로 붙는다
print("상태:", r.status_code, "| 성공?", r.ok)
print("받은 JSON:", r.json())
print("가격:", r.json()["price"])
server.shutdown()''',
    note="인터넷 주소 대신 같은 컴퓨터 안에 연습용 작은 서버를 켜서 진짜 요청을 보냈어요. Colab에서도 그대로 돌아가고, 실제 업무에서는 url 자리에 API 주소만 바꿔 넣으면 됩니다.",
    prompts=[
        ("코드 만들기", "파이썬 requests로 공공데이터포털 같은 API에 날짜 조건(params)을 붙여 GET 요청을 보내고, 상태 번호가 200일 때만 JSON을 읽는 코드를 써 줘. timeout과 오류 처리(try/except)도 넣어 줘. API 키는 코드에 직접 쓰지 말고 환경 변수에서 읽게 해 줘."),
        ("결과 읽기", "requests로 받은 상태 번호가 403, 404, 500일 때 각각 무슨 뜻인지, 내가 먼저 확인할 것을 알려 줘."),
    ],
    trap="timeout을 빼면 서버가 답하지 않을 때 코드가 끝없이 기다려요. 그리고 API 키를 코드에 그대로 적어 GitHub에 올리면 남이 가져다 씁니다. 키는 환경 변수나 Colab의 '보안 비밀'에 두세요.",
    talk=[
        dict(who="x1", mood="think", text="requests.get 한 줄이면 웹페이지가 통째로 와요?"),
        dict(who="moa", mood="report", text="네, 글자로 와요. 그 안에서 필요한 부분을 골라내는 건 다음 카드 BeautifulSoup의 일이에요."),
    ],
)

def flow(ns, out):
    return dict(inp=["주소", "조건 date·size"], does="GET 요청 → 응답", out=[f"상태 {ns['r'].status_code}", f"가격 {ns['r'].json()['price']} (size L)"],
                caps=["웹 주소와 조건을 줘요. 조건은 주소 뒤 ?date=…&size=… 로 붙어요.",
                      "requests가 서버에 요청을 보내고 답을 기다려요.",
                      "상태 200은 '성공'. 답이 JSON이면 .json()으로 바로 사전이 돼요."])
