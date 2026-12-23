import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)\

# 커널 생성
# .getStructuringElement : 커널 생성 메서드
el = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
# 팽창(흰색 점점 두꺼워짐)
dst1 = cv2.dilate(binary, el)
# 침식
dst2 = cv2.erode(binary, el)

cv2.imshow("binary (base)", binary)
cv2.imshow("dst1 (dilate)", dst1)
cv2.imshow("dst2 (erode)", dst2)

cv2.waitKey(0)
cv2.destroyAllWindows()