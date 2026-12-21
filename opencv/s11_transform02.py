# resize
import cv2
import numpy as np

# 1. cv2.INTER_NEAREST
# - 결과 이미지의 각 필섹과 가까운 원본 픽셀값을 그대로 복구

# 2. cv2.INTER_CUBIC
# - 주변 4x4(16개) 이웃 픽셀에 3차 다항식 가중치르르 적용해 부드럽게 계산하는 방법
# 화질에 매끄럽고 선명하지만 연산량이 많다

img = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_COLOR)
# dst1 = cv2.resize(img, (100, 100), interpolation=cv2.INTER_NEAREST)
# dst2 = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_NEAREST)

# dst3 = cv2.resize(img, (100, 100), interpolation=cv2.INTER_CUBIC)
# dst4 = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_CUBIC)

# cv2.imshow("img", img)
# cv2.imshow("dst1", dst1)
# cv2.imshow("dst2", dst2)
# cv2.imshow("dst3", dst3)
# cv2.imshow("dst4", dst4)

cv2.imshow("img", img[300: 500, 300: 500])
cv2.imshow("img", img)

cv2.waitKey(0)
cv2.destroyAllWindows()