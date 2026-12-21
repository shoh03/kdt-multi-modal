import cv2
import matplotlib.pyplot as plt

img_gray = cv2.imread("./images/car_m.jpg", cv2.IMREAD_GRAYSCALE)

# IMREAD_COLOR: BGR
img_color_bgr = cv2.imread("./images/car_m.jpg", cv2.IMREAD_COLOR)

# COLOR_BGR2RGB: BGR -> RGB
img_color_rgb = cv2.cvtColor(img_color_bgr, cv2.COLOR_BGR2RGB)

# 멧플로립 그레이스케일
plt.subplot(121)
plt.axis("off")
plt.imshow(img_gray, cmap="gray")

plt.subplot(122)
plt.axis("off")
# plt.imshow(img_color_bgr)
plt.imshow(img_color_rgb)
plt.show()





















