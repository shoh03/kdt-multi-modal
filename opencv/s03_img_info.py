import cv2

img_gray = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_GRAYSCALE)
print("img_gray type: ", type(img_gray))
print("img_gray shape: ", img_gray.shape) # (500, 500) (높이, 너비)
print("img_gray dtype: ", img_gray.dtype)

img_color = cv2.imread("./images/car_original.jpg", cv2.IMREAD_COLOR) # BGR
print("img_gray type: ", type(img_color))
print("img_gray shape: ", img_color.shape) # (500, 500, 3) (높이, 너비, 채널)
print("img_gray dtype: ", img_color.dtype)


# 컬러와 그레이스케일 구분
if len(img_color.shape) == 3:
    print("color")
elif len(img_color.shape) == 2:
    print("gray")

# 너비 높이
h, w = img_color.shape[:2]
print("이미지 너비 px: ", w)
print("이미지 높이 px: ", h)

# 특정 값으로 색 정보를 마스킹(mask)
img_color[:, :] = (255, 50, 120)
cv2.imshow("img_color", img_color)
cv2.waitKey(0)





