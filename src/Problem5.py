import cv2
import numpy as np

# 1. 이미지 불러오기 (준비한 사과 또는 오렌지 이미지 파일명으로 변경하세요)
img = cv2.imread('./orange.jpg')

if img is None:
    print("이미지를 불러올 수 없습니다. 파일명과 경로를 확인해주세요.")
else:
    # 2. 그레이스케일 변환 및 노이즈 제거
    # 허프 원 검출은 노이즈에 매우 민감하므로 블러링 처리가 필수적입니다.
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray_blurred = cv2.medianBlur(gray, 9) # 소금-후추 노이즈 제거에 탁월한 미디언 블러 적용

    # 3. 허프 원 변환 적용 (cv2.HoughCircles)
    # 이미지에 따라 minDist, param2, minRadius, maxRadius 값을 조절해야 합니다.
    circles = cv2.HoughCircles(
        gray_blurred, 
        cv2.HOUGH_GRADIENT, 
        dp=1,            # 해상도 비율 (1은 원본과 동일)
        minDist=50,      # 검출될 원 중심들 간의 최소 거리 (원들이 너무 겹치면 이 값을 키우세요)
        param1=50,       # Canny 에지 검출기의 높은 임계값
        param2=40,       # 중심점 검출을 위한 누적 임계값 (이 값이 낮을수록 억지로 더 많은 원을 찾으려 함)
        minRadius=10,    # 검출할 원의 최소 반지름
        maxRadius=150    # 검출할 원의 최대 반지름
    )

    # 4. 검출된 원 그리기
    if circles is not None:
        # 검출된 원의 중심 좌표(x, y)와 반지름(r)을 소수점에서 정수형으로 변환
        circles = np.uint16(np.around(circles))
        
        for i in circles[0, :]:
            # 바깥쪽 원 그리기 (초록색, 선 두께 2)
            cv2.circle(img, (i[0], i[1]), i[2], (0, 255, 0), 2)
            # 원의 중심점 그리기 (빨간색, 선 두께 3)
            cv2.circle(img, (i[0], i[1]), 2, (0, 0, 255), 3)

    # 5. 결과 출력
    cv2.imshow('Hough Circle Detection', img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()