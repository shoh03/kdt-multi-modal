import cv2
import numpy as np
import easyocr
from PIL import ImageFont, ImageDraw, Image

ocr_reader = easyocr.Reader(["ko"])

img_path = r"./images/car_number02.jpg"
img = cv2.imread(img_path)
if img is None:
    raise FileNotFoundError(f"이미지를 불러올 수 없습니다. {img_path}")

vis_img = img.copy()
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 1. 노이즈 필터
# cv2.bilateralFilter(gray_img, 필터 크기, (색상), (공간))
denoised_img = cv2.bilateralFilter(gray_img, 9, 75, 75)

# 2. 이진화(otsu 자동 임계값 지정)
_, binary_img = cv2.threshold(denoised_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 3. 엣지 검출
edges = cv2.Canny(binary_img, 50, 150)

ocr_imgs = [img, binary_img, edges]
detected_license_plates = {}

# 4. 반복을 돌면서 글자를 탐지하고 반환
for ocr_img in ocr_imgs:

    # bbox(좌표), text(글자), prob(확률) = readtext()
    detected_texts = ocr_reader.readtext(ocr_img)
    for bbox, text, prob in detected_texts:
        cleaned_text = text.strip()
        print(cleaned_text)

        # 조건에 해당하는 글자를 찾는 로직
        # 글자가 7글자 이상, 숫자가 1개이상 포함 되어야함
        if len(cleaned_text) >= 7 and any(c.isdigit() for c in cleaned_text):
            # bbox: [[198, 148], [383, 179], [324, 353], [124, 311]]
            (tl, tr, br, bl) = bbox 
            tl, tr, br, bl = tuple(map(tuple, [tl, tr, br, bl]))

            # width, height 계산
            width = br[0] - tl[0]
            height = br[1] - tl[1]
            aspect_ratio = width / height if height > 0 else 0

            # 검출된 텍스트 후보 중 "번호판 다운 모양의 후보"
            # 여러번 인식된 결과 중 가장 믿을만한 prob이 높은 것 하나만 가져오기
            # print("text", text)
            # print("prob", prob)
            # print("aspect_ratio", aspect_ratio)
            if 2.0 <= aspect_ratio <= 5.0:
                if (
                    cleaned_text not in detected_license_plates
                    or detected_license_plates[cleaned_text][1] < prob
                ):
                    detected_license_plates[cleaned_text] = (bbox, prob)


# bbox박스를 이미지위에 표현
if detected_license_plates:
    best_text = max(
        detected_license_plates,
        key=lambda x: detected_license_plates[x][1]
    )

    best_bbox, best_prob = detected_license_plates[best_text]
    (tl, tr, br, bl) = best_bbox
    tl = tuple(map(int, tl))
    br = tuple(map(int, br))

    cv2.rectangle(vis_img, tl, br, (0, 0, 255), 2)

    # text_pos = (tl[0], max(tl[1] - 10, 20))
    # cv2.putText(vis_img, best_text, text_pos, cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)
    # print(f"감지된 번호판: {best_text}(신뢰도: {best_prob})")

    # 한글을 PIL로 대체
    pil_img = Image.fromarray(cv2.cvtColor(vis_img, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_img)
    font = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", 30)
    text_pos = (tl[0], max(tl[1] - 40, 0))
    draw.text(text_pos, best_text, font=font, fill=(255, 0, 0))
    vis_img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)


else:
    print("감지된 번호판이 없습니다")

cv2.imshow("binary_img", binary_img)
cv2.imshow("Detected License Plates", vis_img)
cv2.waitKey(0)
cv2.destroyAllWindows()