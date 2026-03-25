import cv2
import numpy as np

# 마우스 상태와 좌표 저장 변수
drawing = False
pt = (-1, -1)

# 마우스 콜백 함수 정의
def draw_blur(event, x, y, flags, param):
    global drawing, pt

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        pt = (x, y)

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            # 브러쉬가 지나간 자리를 마스크(mask) 이미지에 흰색(255)으로 칠함 (두께: 20)
            cv2.line(mask, pt, (x, y), 255, 20)
            pt = (x, y)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.line(mask, pt, (x, y), 255, 20)

# 1. 원본 이미지 불러오기
img = cv2.imread('./cat.jpeg')

if img is None:
    print("이미지를 불러올 수 없습니다.")
else:
    # 2. 전체 이미지에 가우시안 블러가 적용된 복사본 미리 생성
    # 커널 크기를 (21, 21)로 설정하여 붓이 지나간 효과가 확연히 보이도록 함
    blurred_img = cv2.GaussianBlur(img, (21, 21), 0)

    # 3. 브러쉬 궤적을 기록할 단일 채널(흑백) 빈 마스크 생성 (초기값 0 = 검은색)
    mask = np.zeros(img.shape[:2], dtype=np.uint8)

    # 윈도우 생성 및 콜백 등록
    cv2.namedWindow('Blur Brush Window')
    cv2.setMouseCallback('Blur Brush Window', draw_blur)

    while True:
        # 4. 출력용 이미지 생성 (원본 복사)
        result = img.copy()
        
        # 5. 핵심: 마스크에서 흰색(255)으로 칠해진 부분만 블러 이미지의 픽셀로 교체
        result[mask == 255] = blurred_img[mask == 255]

        cv2.imshow('Blur Brush Window', result)

        # ESC 키(27)를 누르면 종료
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cv2.destroyAllWindows()