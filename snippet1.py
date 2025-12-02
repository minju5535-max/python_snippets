

# 라이브러리 - code snippets

# datetime : 날짜 및 시간 데이터를 생성, 조직
# 현재 시간
from datetime import datetime, timedelta
now = datetime.now()
print(f"현재 시간 :{now}")

# 5일 후의 시간 계산
future_Date = now + timedelta(days=5)
print(f"5일 후: {future_Date}")

# 시간 차이 계산
start_time = datetime(2025, 11, 19, 9, 0)
end_time = datetime(2025, 11, 19, 17, 0)
duration = end_time - start_time
print(f"활동 지속 시간 : {duration}")

# 포맷 바꾸기
from datetime import datetime
now = datetime.now()
print(now.strftime("%Y년 %m월 %d일 %H:%M:%S"))
# 예: 2025년 11월 20일 18:35:10

# pandas : 데이터 조작 및 분석 도구 
# DateFrame(표) 만들기
import pandas as pd

data = {
    "이름": ["철수", "영희", "민수"],
    "나이": [20, 21, 19],
    "점수": [85, 92, 78]
}
df = pd.DataFrame(data)
print(df)

# matplotlib : 숫자, 데이터를 그림으로 보여주는 도구
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
subject1 = [10, 20, 15, 25, 22]
subject2 = [8, 18, 13, 20, 24]

plt.plot(days, subject1, label="과목1")
plt.plot(days, subject2, label="과목2")

plt.title("과목별 공부시간 변화")
plt.xlabel("날짜")
plt.ylabel("공부시간")
plt.legend()  # label들을 모아서 범례 상자 표시
plt.show()