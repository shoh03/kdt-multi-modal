import cv2
import sys
import os

# video 무료 소스 
# - https://pixabay.com/ko/videos/
# - https://www.pexels.com/

# VideoCapture
cap = cv2.VideoCapture("./videos/cat.mp4")

if not cap.isOpened():
    print("동영상을 불러올 수 없습니다.")
    sys.exit()

# 동영상 정보 출력
print("동영상 불러오기 완료했습니다.")
print(f"동영상 가로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}")
print(f"동영상 세로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f"동영상 프레임 수: {int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}")  # 동영상 전체 프레임 수

# FPS(Frame Per Second): 초당 표시되거나 처리되는 프레임 수(보통 30)
print(f"FPS: {cap.get(cv2.CAP_PROP_FPS)}")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("frame", frame)

    # 사용자가 입력한 값(waitKey(10))이 esc키(27)이면 종료
    if cv2.waitKey(10) == 27:
        break

cap.release()
cv2.destroyAllWindows()














