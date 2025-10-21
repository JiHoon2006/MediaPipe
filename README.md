# 🧠 MediaPipe 실습 프로젝트

## 📘 실습 개요
이 프로젝트는 **국립한경대학교 ICT 로봇기계공학부 공학설계입문 – 인공지능 기초 수업**의 MediaPipe 실습 내용을 정리한 것입니다.  
MediaPipe를 활용하여 손, 얼굴, 배경 분리 등의 비전 AI 기능을 Python 환경에서 직접 구현하고 테스트하였습니다.

---

## ⚙️ 1. VS Code 프로젝트 생성
1. 폴더 생성: `MediaPipe`
2. VS Code에서 해당 폴더 열기  
3. 터미널 실행 (`Ctrl + ~`)

---

## 🐍 2. Python 버전 확인 및 설치
- MediaPipe는 **Python 3.9 ~ 3.12** 버전에서만 작동합니다.

### 🔹 버전 확인
```bash
py -0
```
> Python 3.9~3.12 버전이 표시되지 않으면 Python 3.12를 설치해야 합니다.

### 🔹 Python 3.12 설치
- [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/) 접속  
  → “Python 3.12.10 (64-bit)” 다운로드 및 설치  
- 설치 파일 이름: `python-3.12.10-amd64.exe`  
- 한경대 AIOT 서버에서도 다운로드 가능:  
  [http://aiot.hknu.ac.kr/download/python-3.12.10-amd64.exe](http://aiot.hknu.ac.kr/download/python-3.12.10-amd64.exe)

> 설치 시 “Add python.exe to PATH”는 **체크하지 말고** 그냥 설치 (낮은 버전 충돌 방지)

---

## 🧱 3. 가상환경 생성 및 진입

### 🔹 가상환경 생성
```bash
py -3.12 -m venv .venv
```
- `.venv` 폴더가 생성됨  
- 안 보일 경우:  
  - `Ctrl + ,` → “files.exclude” 검색 → “**/.venv” 부분의 X표시 해제

### 🔹 가상환경 진입
```bash
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scriptsctivate
```
> 터미널 앞에 `(.venv)` 표시가 보이면 성공  
> 종료 시 `deactivate` 입력  
> 완전히 삭제하려면 `.venv` 폴더 삭제

---

## 📦 4. 패키지 설치

1. `requirements.txt` 파일을 프로젝트 폴더에 복사  
2. 아래 명령어를 순서대로 실행:
```bash
python.exe -m pip install --upgrade pip
pip install -r requirements.txt
```
3. 설치 완료 확인:
```bash
pip list
```
> 설치 중 `Error` 메시지가 나오면 의존성 문제 → 재설치 필요

---

## ✋ 5. 손 인식 (Hand Detection)

### 🔹 파일 구성
- `hand_detector.py`
- `hand.mp4` (테스트 영상)

### 🔹 실행 방법
```bash
python hand_detector.py
```
- 웹캠이 연결된 경우 → `cv2.VideoCapture(0)`  
- 웹캠이 없는 경우 → `cv2.VideoCapture("hand.mp4")`  
- 종료 → `ESC` 키

### 🔹 주요 기능
- MediaPipe Hands API를 이용한 **손 랜드마크(21개 포인트)** 인식  
- 손가락 관절 위치 추적 및 시각화  
- 실시간 분석 (약 20~30 FPS)

---

## 😊 6. 얼굴 인식 (Face Detection)

### 🔹 파일 구성
- `face_detector.py`
- `face.mp4` (테스트 영상)

### 🔹 실행
```bash
python face_detector.py
```

### 🔹 내용 요약
- MediaPipe Face Detection을 사용하여 얼굴 위치 및 키포인트 인식  
- `yt-dlp`를 설치하면 YouTube 영상도 입력으로 가능:
```bash
pip install yt-dlp
```
### 🔹 참고
- `hand_detector.py`를 변형한 구조  
- 입력 소스와 모델만 변경  
- `cv2.VideoCapture(0)`이 작동하지 않으면 장치 번호 `1`, `2`, `3` 시도

---

## 🌈 7. 이미지 분할 (Image Segmentation)

### 🔹 파일 구성
- `selfie_segmentation.py`

### 🔹 기능 설명
- MediaPipe의 **Selfie Segmentation** 모델 사용  
- 인물과 배경을 픽셀 단위로 분리  
- `cv2.GaussianBlur()`를 활용해 배경 흐림(Blur) 강도 조정 가능  

| 기본 Blur | 강한 Blur |
|------------|------------|
| ![기본](example1.png) | ![강함](example2.png) |

---

## 🧠 참고 및 응용 아이디어
- 손 인식 → 제스처로 기기 제어  
- 얼굴 인식 → 감정 분석 / 표정 추적  
- Segmentation → 배경 교체 / 인물 추출  
- 참고 문서: [https://ai.google.dev/edge/mediapipe/](https://ai.google.dev/edge/mediapipe/)

---

📍 **작성자:** (본인 이름 기입)  
📅 **실습일자:** 2025년 10월 21일  
🎓 **과목:** 인공지능 기초 (공학설계입문)  
👨‍🏫 **지도교수:** 최현호 교수님 (hhchoi@hknu.ac.kr)
