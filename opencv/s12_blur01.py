import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/cat_m.jpg")

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

dst1 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 이미지 블러
# .blur(이미지, (행렬크기))
dst2 = cv2.blur(img, (10,10))

plt.figure(figsize=(10, 5))
for i, k in enumerate([1, 5, 10]):
    kernel = np.ones((k, k), dtype=np.float32) / k ** 2
    filtering= cv2.filter2D(dst1, -1, kernel)
    plt.subplot(1, 3, i + 1)
    plt.imshow(filtering)
    plt.title(f"kernel size: {k}")
    plt.axis("off")

plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()
