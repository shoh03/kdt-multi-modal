import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/face.jpg")

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

# 블러를 처리할 영역
srcQuad = np.array([[167, 221], [200, 442], [375, 447], [407, 211]], np.int32)

# 전체 이미지에 가우시안 블러
blurred = cv2.GaussianBlur(img, (31, 31), 15)

# 마스크를 넣고 싶은 영역만 흰색으로 칠하는 마스크를 생성
mask = np.zeros(img.shape[:2], dtype=np.uint8)
cv2.fillPoly(mask, [srcQuad], 255)

# 마스크 씌운 영역은 블러 이미지로 들어가고, 나머지는 원본 이미지를 사용
result = np.where(mask[:, :, None] == 255, blurred, img)

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
result_rgb = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(result_rgb)
plt.title("Blurred Image")
plt.axis("off")

plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()