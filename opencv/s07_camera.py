import cv2
import sys
import os


# 0: 기본 카메라(웹켐) 장치 인덱스
# 1: 두번째로 인식된 카메라 장치
# 2: 기본 카메라(웹켐) 장치 인덱스
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    sys.exit()

print("카메라 불러오기 완료했습니다.")
print(f"카메라 가로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}")
print(f"카메라 세로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f"카메라 프레임 수: {int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}")  # 동영상 전체 프레임 수
print(f"카메라 FPS: {cap.get(cv2.CAP_PROP_FPS)}")

# 1. 카메라 불러오기
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # -1: 모두 반전
    # 0: 상하 반전
    # 1: 좌우 반전
    frame = cv2.flip(frame, 1)

    cv2.imshow("frame", frame)

    if cv2.waitKey(10) == 27:
        break

cap.release()
cv2.destroyAllWindows()