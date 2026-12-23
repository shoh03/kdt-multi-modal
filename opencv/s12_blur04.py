import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/moon_m.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

# medianBlur
dst1 = cv2.medianBlur(img, 5)

cv2.imshow("img", img)
cv2.imshow("dst1", dst1)

cv2.waitKey(0)
cv2.destroyAllWindows()