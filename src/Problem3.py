import cv2
import numpy as np

# 1. 이미지 불러오기
img = cv2.imread('./cat.jpeg')

if img is None:
    print("이미지를 불러올 수 없습니다.")
else:
    # 2. 가우시안 스무딩 커널
    gaussian_kernel = np.array([
        [1,  4,  6,  4, 1],
        [4, 16, 24, 16, 4],
        [6, 24, 36, 24, 6],
        [4, 16, 24, 16, 4],
        [1,  4,  6,  4, 1]
    ], dtype=np.float32) / 256.0

    # 3. 다양한 엠보싱 커널 생성 (수치 변경 적용)
    
    # 커널 1: 기본 (좌측 상단에서 빛이 들어오는 느낌)
    emboss_kernel1 = np.array([
        [-1, -1,  0],
        [-1,  0,  1],
        [ 0,  1,  1]
    ], dtype=np.float32)

    # 커널 2: 빛 방향 반전 (우측 하단에서 빛이 들어오는 느낌 - 부호 반대)
    emboss_kernel2 = np.array([
        [ 1,  1,  0],
        [ 1,  0, -1],
        [ 0, -1, -1]
    ], dtype=np.float32)

    # 커널 3: 깊이 강화 (수치를 키워 명암 대비를 강하게 함)
    emboss_kernel3 = np.array([
        [-2, -1,  0],
        [-1,  0,  1],
        [ 0,  1,  2]
    ], dtype=np.float32)

    # 4. 컨볼루션 연산 적용
    smoothed_img = cv2.filter2D(img, -1, gaussian_kernel)
    embossed1 = cv2.filter2D(img, -1, emboss_kernel1, delta=128)
    embossed2 = cv2.filter2D(img, -1, emboss_kernel2, delta=128)
    embossed3 = cv2.filter2D(img, -1, emboss_kernel3, delta=128)

    # 5. 결과 출력
    cv2.imshow('Original', img)
    cv2.imshow('Gaussian', smoothed_img)
    cv2.imshow('Emboss 1 (Top-Left Light)', embossed1)
    cv2.imshow('Emboss 2 (Bottom-Right Light)', embossed2)
    cv2.imshow('Emboss 3 (Strong Depth)', embossed3)

    cv2.waitKey(0)
    cv2.destroyAllWindows()