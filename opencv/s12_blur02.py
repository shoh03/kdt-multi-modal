import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/cat_m.jpg")

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

# 가우시안 블러
# .GaussianBlur(이미지, (커널 사이즈 자동 부여), 스프레드값(블러된 부분과 아닌 부분의 경계선을 얼마나 흐릿하게 만들건지))
dst1 = cv2.GaussianBlur(img, (0, 0), 2)
dst2 = cv2.blur(img, (5, 5))

cv2.imshow("img", img)
cv2.imshow("dst1", dst1)
cv2.imshow("dst2", dst2)

cv2.waitKey(0)
cv2.destroyAllWindows()