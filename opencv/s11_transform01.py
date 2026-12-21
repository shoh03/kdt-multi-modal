# position
import cv2
import numpy as np

img = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_COLOR)

# np.array([x축 이동량, y축 이동량])
aff = np.array([[1, 0, 100], [0, 1, 100]], dtype=np.float32)
dst = cv2.warpAffine(img, aff, (0, 0))

cv2.imshow("img", dst)
cv2.imshow("img", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()