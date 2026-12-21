import cv2
import numpy as np

img = np.full((500, 500, 3), 255, np.uint8)

# # 1. line: 직선
# # cv2.line(이미지, (to), (from), (BGR), 굵기(weight))
# cv2.line(img, (100, 100), (200, 200), (0, 255, 0), 3)
# cv2.line(img, (100, 100), (200, 400), (0, 255, 0), 3)

# # 2. rectangle: 사각형
# # cv2.rectangle(이미지, (x, y, width, height), (BGR), thickness)
# cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), 1)
# cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), -1)

# 3. circle: 원형
# cv2.circle(이미지, (중심 좌표), 반지름, (BGR), 굵기(weight))
# cv2.circle(img, (250,250), 240, (0, 0, 255), 2)

# 4. putText: 텍스트
# cv2.putText(이미지, "문자열", (텍스트 시작 좌표), 폰트페이스, 폰트 크기(ENUM), 라인 타입)
cv2.putText(img, "Dangerous Diagonal", (30, 200), cv2.FONT_HERSHEY_PLAIN, 1, cv2.LINE_4)


cv2.imshow("img", img)
cv2.waitKey(0)

