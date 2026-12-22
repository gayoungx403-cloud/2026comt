people = int(input("참석자의 수를 입력하세요:"))
chicken = people * 1
beer = people * 2
cake = people * 4
print("치킨의 수:", chicken)
print("음료의 수:", beer)
print("케이크의 수:", cake)

weight = float(input("체중(kg)을 입력하세요:"))
height = float(input("키(cm)를 입력하세요:"))
height = height / 100
bmi = weight / (height * height)
print("BMI:", bmi)

import math
#정사각형
s = float(input("정사각형 한 변의 길이:"))
square = s * s
#직사각형
a = float(input("직사각형 가로:"))
b = float(input("직사각형 세로:"))
rectangle = a * b
#삼각형
b = float(input("삼각형 밑변:"))
h = float(input("삼각형 높이:"))
triangle = 0.5 * b * h
#평행사변형
b = float(input("평행사변형 밑변:"))
h = float(input("평행사변형 높이:"))
parallelogram = b * h
#사다리꼴
a = float(input("사다리꼴 윗변:"))
b = float(input("사다리꼴 아랫변:"))
h = float(input("사다리꼴 높이:"))
trapezoid = h * (a + b) / 2
#정육면체
l = float(input("정육면체 한 변의 길이:"))
cube = 6 * 1**2
#직육면체
a = float(input("직육면체 가로:"))
b = float(input("직육면체 세로:"))
c = float(input("직육면체 높이:"))
box = 2*a*b + 2*a*c + 2*b*c
#원형고리
R = float(input("원형고리 바깥 반지름:"))
r = float(input("원형고리 안쪽 반지름:"))
ring = math.pi * (R**2 - r**2)
#결과출력
print("정사각형의 넓이:", square)
print("직사각형의 넓이:",rectangle)
print("삼각형의 넓이:", triangle)
print("평행사변형의 넓이:", parallelogram)
print("사다리꼴의 넓이:", trapezoid)
print("정육면체의 겉넓이:",cube)
print("직육면체의 겉넓이:", box)
print("원형고리의 넓이:", ring)




