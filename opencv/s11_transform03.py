# rotate
import cv2
import numpy as np

img = cv2.imread("./images/cat_m.jpg")

# cv2.getRotationMatrix2D(중심좌표, 각도, 크기 비율)
center = img.shape[0] / 2, img.shape[1] / 2
rotate = cv2.getRotationMatrix2D(center, 30, 0.5)
dst = cv2.warpAffine(img, rotate, (0, 0))

cv2.imshow("img", img)
cv2.imshow("dst", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()