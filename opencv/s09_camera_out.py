import cv2
import sys
import os

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    sys.exit()

print("카메라 불러오기 완료했습니다.")
print(f"카메라 가로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}")
print(f"카메라 세로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f"카메라 프레임 수: {int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}")  # 동영상 전체 프레임 수
print(f"카메라 FPS: {cap.get(cv2.CAP_PROP_FPS)}")
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_cnt = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)
print(f"가로: {w}, 세로: {h}, 총 프레임 수: {frame_cnt}, FPS: {fps}")


fourcc = cv2.VideoWriter_fourcc(*"DIVX")
out_path = "./videos/out/camera_out.avi"

os.makedirs(os.path.dirname(out_path), exist_ok=True)
out = cv2.VideoWriter(out_path, fourcc, fps, (w, h))

# 1. 카메라 불러오기
while True:
    ret, frame = cap.read()
    if not ret:
        break

    out.write(frame)
    cv2.imshow("frame", frame)

    if cv2.waitKey(10) == 27:
        break


cap.release()
cv2.destroyAllWindows()

print("카메라 저장 완료")