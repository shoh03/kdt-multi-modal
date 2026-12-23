# 외곽선
import cv2
import numpy as np
import matplotlib.pyplot as plt
import random

img = cv2.imread("./images/cat_2d.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# 외곽선 검출 메서드(.findContours)
# cv2.findContours(이미지, 검색 모드, 근사화 방법)
# RETR_CCOMP: 외곽선 계층을 두 개의 레벨(외곽, 내부 구성)로 구분하여 찾기
# CHAIN_APPROX_NONE: 모든 좌표를 생략하지 않고 봄
contours, hierarchy = cv2.findContours(binary, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)

# contours: 검출된 외곽선을 이루는 경계 픽셀 [x, y](배열)
# hierarchy: 검출된 외곽선간의 순서(형제 관계)를 나타내는 값(배열)

dst = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
print(color)

# 외곽선 그리기
# drawContours(이미지, 외곽선 좌표 리스트, 인덱스, 색상, 두께)
cv2.drawContours(dst, contours, -1, color, 3)
cv2.imshow("img", img)
cv2.imshow("dst", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()








