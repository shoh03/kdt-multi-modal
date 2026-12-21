import cv2
import sys
import os

video_path = "./videos/duck.mp4"
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("동영상을 불러올 수 없습니다.")
    sys.exit()

w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_cnt = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)

print(f"가로: {w}, 세로: {h}, 총 프레임 수: {frame_cnt}, FPS: {fps}")

# .fourcc(Four Character Code): 인코딩 코덱
fourcc = cv2.VideoWriter_fourcc(*"DIVX")

out_path = "./videos/out/duck_out02.avi"

# 없으면 생성
os.makedirs(os.path.dirname(out_path), exist_ok=True)
out = cv2.VideoWriter(out_path, fourcc, fps, (w, h))

# 원하는 시간만큼 저장
# 프레임 30 == 1초
start_frame = 300
end_frame = 630

cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)
frame_idx = start_frame

while frame_idx < end_frame:
    ret, frame = cap.read()
    if not ret:
        break

    # frame 변형시키면 변형된채로 내보낼 수 있음

    out.write(frame)
    frame_idx += 1


cap.release()
out.release()
cv2.destroyAllWindows()

print("저장 완료")
