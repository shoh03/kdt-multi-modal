# rotate
import cv2
import numpy as np

pts = []

def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDBLCLK and len(pts) < 4:
        pts.append([x, y])
        print(f"점 {len(pts)}: ({x}, {y})")

        cv2.circle(param, (x, y), 6, (0, 0, 255), -1)
        cv2.imshow("pick", param)

        if len(pts) == 4:
            print("\nsrcQuad =", pts)

# img = cv2.imread("./images/card_m.jpg")
img = cv2.imread("./images/utang.jpg")
canvas = img.copy()

cv2.imshow("pick", canvas)
cv2.setMouseCallback("pick", on_mouse, canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()