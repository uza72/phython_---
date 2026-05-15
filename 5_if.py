q=200
w=200

#if가 참이기 때문에 실행하고 if에서 바로 코드블럭을 빠져 나감
if q > w:
  print("q is grater than w")
elif q == w:
  print("q and w are equal")
else:
  print("q is greater than w")

#일반적인 다른 개발언어에서 if else if = 첫번째 조건이 거짓이면 다음조건 실행
#파이썬은 그냥 else

a = 33
b = 200
if b > a: 
  print("b is greater than a")
  
  #파이썬은 여타 개발과 달리 '코드블럭'을 ':'로 만듦, 
  #그러나 꼭 들여쓰기 된 상태에서 print를 해야 함 아니면 오타로 인식


ifstatement = '''
파이썬 가정법
조건문
'''