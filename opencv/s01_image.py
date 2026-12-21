import cv2

# print("현재 opencv 버전", cv2.__version__)

# imread: 이미지를 cv에서 읽어오는 메서드
img1 = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_GRAYSCALE)
# 불러온 이미지를 보여주는 메서드
cv2.imshow("img1", img1)
# waitKey: 이미지창을 고정시키는 메서드
cv2.waitKey()

# 트루컬러
img2 = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_COLOR)
cv2.imshow("img2", img2)





cv2. waitKey()







