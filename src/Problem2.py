import cv2
import numpy as np

# 1. 이미지 불러오기 (그레이스케일로 읽기)
# 테스트를 위해 글씨나 도형이 포함된 이미지를 준비해주세요.
img_gray = cv2.imread('./test1.jpg', cv2.IMREAD_GRAYSCALE)

if img_gray is None:
    print("이미지를 불러올 수 없습니다. 파일명과 경로를 확인해주세요.")
else:
    # 모폴로지 연산을 위해 이진화 처리 (흑백 대비를 명확히 함)
    _, img_binary = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)

    # 2. 구조 요소(커널) 생성: 5x5 크기의 1로 채워진 행렬
    kernel = np.ones((5, 5), np.uint8)

    # 3. 모폴로지 연산 적용
    # 침식 (Erosion): 객체 영역을 깎아냄
    erosion = cv2.erode(img_binary, kernel, iterations=1)

    # 팽창 (Dilation): 객체 영역을 확장함
    dilation = cv2.dilate(img_binary, kernel, iterations=1)

    # 열림 (Opening): 침식 후 팽창 (배경의 노이즈 제거에 효과적)
    opening = cv2.morphologyEx(img_binary, cv2.MORPH_OPEN, kernel)

    # 닫힘 (Closing): 팽창 후 침식 (객체 내부의 구멍을 메우는 데 효과적)
    closing = cv2.morphologyEx(img_binary, cv2.MORPH_CLOSE, kernel)

    # 4. 결과 출력
    # 여러 이미지를 한 번에 비교하기 쉽도록 화면에 띄웁니다.
    cv2.imshow('Original (Binary)', img_binary)
    cv2.imshow('Erosion', erosion)
    cv2.imshow('Dilation', dilation)
    cv2.imshow('Opening', opening)
    cv2.imshow('Closing', closing)

    cv2.waitKey(0)
    cv2.destroyAllWindows()