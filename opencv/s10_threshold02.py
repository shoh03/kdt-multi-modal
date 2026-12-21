import cv2
import matplotlib.pyplot as plt

img = cv2.imread("./images/orange.jpg", cv2.IMREAD_GRAYSCALE)
if img is None:
    raise FileNotFoundError("이미지를 불러올 수 없습니다")

# 히스토그램 계산
th, dst = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
print("threshold: ", th)

cv2.imshow("img", img)
cv2.imshow("dst", dst)

cv2.waitKey(0)
cv2.destroyAllWindows()