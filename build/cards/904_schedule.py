CARD = dict(
    id="schedule", part=9, order=4, lib="schedule", pip="pip install schedule", colab="!pip install schedule (상시 실행은 내 PC·서버)",
    title="정해진 시각에 자동 실행",
    role="'매일 9시', '10분마다'처럼 사람 말에 가까운 문장으로 함수를 예약해 반복 실행한다.",
    life="알람 시계와 할 일 목록",
    why="매일 아침 보고서를 직접 실행하면 언젠가 꼭 빠뜨려요. 예약해 두면 사람이 없어도 돌아갑니다.",
    run="pc",
    code='''import schedule, time

log = []
def make_report():
    log.append("report")

schedule.every().day.at("09:00").do(make_report)     # 매일 오전 9시
job = schedule.every(1).seconds.do(make_report)       # 시험용: 1초마다
print("예약된 일:", len(schedule.get_jobs()), "개")

start = time.time()
while time.time() - start < 3.2:                      # 3초 동안만 돌려 본다
    schedule.run_pending()                            # 때가 된 일을 실행
    time.sleep(0.1)
print("3초 동안 실행 횟수:", len(log))
schedule.clear()''',
    note="schedule은 이 파이썬이 켜져 있는 동안만 돌아요. 컴퓨터가 꺼져도 돌게 하려면 윈도 작업 스케줄러·리눅스 cron·클라우드 예약 기능을 씁니다.",
    prompts=[
        ("코드 만들기", "파이썬 schedule로 매일 오전 9시에 보고서 함수를, 10분마다 데이터 수집 함수를 실행하는 코드를 써 줘. 오류가 나도 멈추지 않게 try/except와 로그 남기기도 넣어 줘."),
        ("결과 읽기", "schedule과 윈도 작업 스케줄러(또는 cron) 중 무엇을 써야 할지, 컴퓨터가 꺼지거나 잠자기 모드일 때 어떻게 되는지 비교해 줘."),
    ],
    trap="while 반복문 안의 run_pending()이 있어야 예약이 실행돼요. 예약만 하고 반복문을 빼면 아무 일도 일어나지 않아요. 그리고 Colab은 오래 두면 연결이 끊겨 상시 예약에 맞지 않습니다.",
    talk=[
        dict(who="x1", mood="think", text="every().day.at('09:00')… 영어 문장 같아요."),
        dict(who="sia", mood="smile", text="네, 그래서 처음 쓰기 쉬워요. 다만 파이썬이 꺼지면 같이 멈춰요. 그건 꼭 기억해 주세요."),
    ],
)

def flow(ns, out):
    n = len(ns["log"])
    return dict(inp=["매일 09:00", "1초마다 (시험)"], does="every · do · run_pending", out=[f"예약 2개", f"3초에 {n}번 실행"],
                caps=["언제, 무엇을 할지 예약해요.",
                      "반복문이 0.1초마다 '때가 된 일 있나?'를 묻고(run_pending), 있으면 실행해요.",
                      f"1초마다 예약한 일이 3초 동안 {n}번 실행됐어요. 9시 예약은 그 시각이 와야 돌아요."])
