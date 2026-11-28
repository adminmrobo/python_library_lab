CARD = dict(
    id="pathlib", part=1, order=4, lib="pathlib", pip="표준 라이브러리", colab="설치 필요 없음",
    title="파일과 폴더 위치 다루기",
    role="폴더를 만들고, 파일 경로를 잇고, 파일이 있는지 확인하고, 폴더 안 파일 목록을 본다.",
    life="서랍장 위치 안내판",
    why="'파일을 못 찾는다'는 초보자 오류 1순위예요. 경로를 글자로 이어 붙이면 윈도·맥 차이로 자주 깨지는데, pathlib은 / 기호로 안전하게 잇습니다.",
    code='''from pathlib import Path

folder = Path("reports")          # 지금 위치 아래 reports 폴더
folder.mkdir(exist_ok=True)        # 없으면 만들고, 있으면 그냥 둔다

f = folder / "sales_0328.txt"      # / 로 경로를 잇는다
f.write_text("coffee,12\\nlatte,7", encoding="utf-8")

print("있나?", f.exists())
print("파일 이름:", f.name, "| 확장자:", f.suffix)
print("txt 파일 목록:", [p.name for p in folder.glob("*.txt")])
print("내용 첫 줄:", f.read_text(encoding="utf-8").splitlines()[0])''',
    prompts=[
        ("코드 만들기", "파이썬 pathlib으로 reports 폴더를 만들고, 그 안에 sales_0328.txt를 저장한 뒤, 파일이 있는지 확인하고 폴더 안의 txt 파일 목록을 보여 주는 코드를 써 줘. os.path 대신 pathlib만 써 줘."),
        ("결과 읽기", "Colab에서 Path('data.csv').exists()가 False로 나와. 왼쪽 파일 창에는 data.csv가 보이는데 왜 그런지, 확인할 순서를 알려 줘."),
    ],
    trap="Colab에서 파일을 올린 위치와 코드가 실행되는 위치(/content)가 다르면 exists()가 False예요. Path.cwd()로 '지금 어디서 실행 중인지'를 먼저 출력해 보세요.",
    talk=[
        dict(who="x1", mood="shock", text="FileNotFoundError가 계속 나요!"),
        dict(who="asst", mood="smile", text="그 오류는 코드보다 '위치' 문제예요. 파일을 열기 전에 exists()로 한 번 물어보는 습관을 들여요."),
    ],
)

def flow(ns, out):
    return dict(inp=["폴더 이름 reports", "파일 이름"], does="Path / mkdir / exists / glob", out=[out.splitlines()[0], ns['f'].name],
                caps=["폴더와 파일 이름을 '경로'로 줘요.",
                      "pathlib이 폴더를 만들고, / 로 경로를 잇고, 파일이 실제로 있는지 확인해요.",
                      f"{ns['f'].name}이 만들어졌고 확인 결과는 '{out.splitlines()[0]}'. 이제 안심하고 열 수 있어요."])
