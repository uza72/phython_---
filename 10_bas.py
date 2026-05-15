#설치한 확장팩은 항상 이 명령어로 사용한다
import matplotlib.pyplot as plt
# 그래프를 그리기 위해 
# 시각화 도구인 매트플롯라이브러리의 파이플롯을 불러오는데,
# 말이 길어서 별칭으로 plt로 부른다

# 아래는 배열을 사용하기 위해 numpy를 불러온다
import numpy as np

#아래는 가로의 배열을 선언한다
x = np.array(["A","B","C","D"])

#아래는 세로의 배열을 선언한다
y = np.array([3,8,1,10])

plt.bar(x,y) #별칭plt에 세부항목인 막대 그래프bar를 통해 가로x,세로y를 그린다는 뜻
#그리고 나면, 화면에서 시각화하는 명령을 아래에 준다
plt.show()