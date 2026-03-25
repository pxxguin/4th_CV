import cv2
import numpy as np

# 1. 이미지 불러오기 (테스트용 도로 이미지 파일명으로 변경하세요)
img = cv2.imread('./car_line.jpg')

if img is None:
    print("이미지를 불러올 수 없습니다. 파일명을 확인해주세요.")
else:
    # 2. 그레이스케일 변환 및 가우시안 블러 (노이즈 제거)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # 3. Canny 에지 검출 (윤곽선 추출)
    edges = cv2.Canny(blur, 50, 150)

    # 4. 관심 영역(ROI, Region of Interest) 설정 수정
    height, width = img.shape[:2]
    
    # 사다리꼴 형태를 화면 하단 전체를 덮도록 넓게 수정
    vertices = np.array([[
        (0, height),                     # 좌측 하단 (화면 맨 왼쪽 아래 끝)
        (width * 0.1, height * 0.3),     # 좌측 상단 (조금 더 위쪽으로)
        (width * 0.9, height * 0.3),     # 우측 상단 
        (width, height)                  # 우측 하단 (화면 맨 오른쪽 아래 끝)
    ]], dtype=np.int32)

    # 검은색 빈 캔버스에 다각형 영역만 흰색(255)으로 채운 마스크 생성
    mask = np.zeros_like(edges)
    cv2.fillPoly(mask, vertices, 255)

    # 에지 이미지와 마스크를 AND 연산하여 도로 부분의 에지만 남김
    masked_edges = cv2.bitwise_and(edges, mask)

    # 5. 확률적 허프 선 변환 (cv2.HoughLinesP)
    # 일반 허프 변환과 달리 선분의 시작점과 끝점 좌표를 반환하여 그리기가 훨씬 쉽습니다.
    lines = cv2.HoughLinesP(
        masked_edges, 
        rho=1,                # 거리 분해능 (픽셀)
        theta=np.pi/180,      # 각도 분해능 (라디안, 여기서는 1도)
        threshold=50,         # 선으로 판단할 최소 교차점(투표) 수
        minLineLength=40,     # 선분의 최소 길이 (이보다 짧은 선은 무시)
        maxLineGap=20         # 선분 사이의 최대 허용 간격 (끊어진 차선을 이어줌)
    )

    # 6. 검출된 선을 원본 이미지 위에 그리기
    # 선을 그릴 빈 투명 캔버스 생성
    line_img = np.zeros_like(img)

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            # 빨간색(0, 0, 255)으로 두께 5의 선 그리기
            cv2.line(line_img, (x1, y1), (x2, y2), (0, 0, 255), 5)

    # 원본 이미지와 선이 그려진 이미지를 합성 (가중치 부여)
    # 원본은 0.8의 투명도, 선 이미지는 1.0의 불투명도로 겹침
    result = cv2.addWeighted(img, 0.8, line_img, 1.0, 0)

    # 7. 과정별 결과 출력 (보고서 작성 시 비교하기 좋습니다)
    cv2.imshow('1. Canny Edges', edges)
    cv2.imshow('2. Masked ROI', masked_edges)
    cv2.imshow('3. Lane Detection Result', result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()