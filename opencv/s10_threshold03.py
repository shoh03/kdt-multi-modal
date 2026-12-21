import cv2
import matplotlib.pyplot as plt

img = cv2.imread("./images/orange.jpg", cv2.IMREAD_GRAYSCALE)
if img is None:
    raise FileNotFoundError("이미지를 불러올 수 없습니다")

dst1 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 5)
dst2 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 9, 5)

items = [
    ("Original", img),
    ("TRHESH_MEAN", dst1),
    ("TRHESH_GAUSSIAN", dst2)
]

fig, axes = plt.subplots(1, 3, figsize=(12,4))

for ax, (title, target) in zip(axes, items):
    ax.imshow(target, cmap("gray"))
    ax.set_title(title)
    ax.axis("off")

plt.show()