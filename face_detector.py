#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp

# =========================================
# 👤 Mediapipe 초기화 (Face Detection)
# =========================================
mp_face = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# model_selection:
#   0 -> 근거리(2m 이내) / 1 -> 원거리(5m 내외)
face = mp_face.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
)

# =========================================
# 📸 카메라/영상 입력
# =========================================
# cap = cv2.VideoCapture(0)              # 기본 카메라 사용 시
cap = cv2.VideoCapture("face.mp4")       # 동영상 파일 사용 시

print("📷 카메라 스트림 시작 — ESC를 눌러 종료합니다.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 프레임을 읽지 못했습니다. 카메라 연결 또는 파일 경로를 확인하세요.")
        break

    # 좌우 반전 (셀카 뷰)
    image = cv2.flip(image, 1)

    # BGR → RGB 변환 (Mediapipe는 RGB 입력을 기대)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 얼굴 검출
    results = face.process(image_rgb)

    # 👀 얼굴 박스/키포인트 그리기
    if results.detections:
        for detection in results.detections:
            # 기본 제공 유틸로 박스/키포인트를 그립니다.
            mp_drawing.draw_detection(image, detection)

            # 추가로 신뢰도 표시 (선택)
            if detection.score:
                score = detection.score[0]
                h, w, _ = image.shape
                # bbox 좌측 상단 근처에 신뢰도 텍스트
                bbox = detection.location_data.relative_bounding_box
                x, y = int(bbox.xmin * w), int(bbox.ymin * h) - 10
                cv2.putText(
                    image,
                    f"{score:.2f}",
                    (max(x, 0), max(y, 0)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                    cv2.LINE_AA
                )

    # 화면 표시
    cv2.imshow('👤 MediaPipe Face Detector', image)

    # ESC 키로 종료
    if cv2.waitKey(5) & 0xFF == 27:
        print("👋 종료합니다.")
        break

# =========================================
# 🔚 종료 처리
# =========================================
cap.release()
cv2.destroyAllWindows()
