import cv2
import numpy as np

# 마우스 상태와 이전 좌표를 저장할 전역 변수 설정
drawing = False 
pt = (-1, -1) 

# 마우스 콜백 함수 정의
def draw_brush(event, x, y, flags, param):
    global drawing, pt

    # 마우스 왼쪽 버튼을 눌렀을 때 (그리기 시작)
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        pt = (x, y)

    # 마우스를 움직일 때 (그리는 중)
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            # 이전 좌표부터 현재 좌표까지 파란색(255, 0, 0), 두께 5의 선을 그림
            cv2.line(img, pt, (x, y), (255, 0, 0), 5) 
            pt = (x, y) # 현재 좌표를 이전 좌표로 업데이트

    # 마우스 왼쪽 버튼을 뗐을 때 (그리기 종료)
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.line(img, pt, (x, y), (255, 0, 0), 5)

# 512x512 크기의 흰색 배경 캔버스 생성
img = np.ones((512, 512, 3), np.uint8) * 255

# 윈도우 창 생성 및 마우스 콜백 함수 등록
cv2.namedWindow('Paint Window')
cv2.setMouseCallback('Paint Window', draw_brush)

while True:
    cv2.imshow('Paint Window', img)
    # ESC 키(27)를 누르면 종료
    if cv2.waitKey(1) & 0xFF == 27: 
        break

cv2.destroyAllWindows()