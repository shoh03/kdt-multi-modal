import cv2
import matplotlib.pyplot as plt

img = cv2.imread("./images/orange.jpg", cv2.IMREAD_GRAYSCALE)
if img is None:
    raise FileNotFoundError("이미지를 불러올 수 없습니다.")

# calcHist(이미지, 채널, mask, 히스토그램의 밝기(구간개수), 히스토그램의 범위(셀 값의 범위 개수))
# 채널: B(0), G(1), R(2)
hist = cv2.calcHist([img], [0], None, [256], [0, 256])

# 임계값(150, 200) 기준으로 이진화
_, dst1 = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY)
_, dst2 = cv2.threshold(img, 200, 255, cv2.THRESH_BINARY)

cv2.imshow("img", img)
cv2.imshow("dst1", dst1)
cv2.imshow("dst2", dst2)

plt.plot(hist)
plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()