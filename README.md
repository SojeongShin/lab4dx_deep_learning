# 제조 AI 딥러닝 과정

이 저장소는 **lab4dx 생산과정의 딥러닝 수업자료**입니다.

머신러닝 복습에서 시작해 신경망, 시계열, 이미지, 객체탐지, 모델 서빙, Transformer까지 다룹니다.

## 노트북

번호 순서대로 진행합니다.

| 파일 | 다루는 것 |
|---|---|
| [01_머신러닝_종합정리와_파이썬_점검](01_머신러닝_종합정리와_파이썬_점검.ipynb) | 파이썬 문법, 데이터 분할, 과적합, 평가 지표 |
| [02_신경망_입문](02_신경망_입문.ipynb) | 뉴런, 은닉층, 학습 과정, PyTorch 기초 |
| [03_과적합과_불균형_그리고_저장](03_과적합과_불균형_그리고_저장.ipynb) | 배치 학습, 조기 종료, 클래스 불균형, 모델 저장 |
| [04_시계열_데이터_다루기](04_시계열_데이터_다루기.ipynb) | 시간 순서대로 나누기, 윈도우 데이터셋 |
| [05_RNN과_LSTM_그리고_이상_탐지](05_RNN과_LSTM_그리고_이상_탐지.ipynb) | RNN·LSTM·GRU, 설비 고장 예측, Autoencoder |
| [06_이미지와_CNN_기초](06_이미지와_CNN_기초.ipynb) | 합성곱, 풀링, 용접 불량 판정 CNN |
| [07_전이학습과_데이터_증강](07_전이학습과_데이터_증강.ipynb) | 사전학습 모델, 미세조정, 이미지 증강 |
| [08_객체탐지_입문](08_객체탐지_입문.ipynb) | 바운딩 박스, IoU·NMS, mAP, YOLO |
| [09_객체탐지_커스텀_학습](09_객체탐지_커스텀_학습.ipynb) | 용접 결함 탐지 모델 학습과 임계값 |
| [10_모델_서빙_Streamlit과_FastAPI](10_모델_서빙_Streamlit과_FastAPI.ipynb) | 추론 함수, 판정 화면, 판정 API |
| [11_Transformer와_LLM](11_Transformer와_LLM.ipynb) | Attention, Transformer 구조, LLM |

`추가학습/`에는 CVAT 라벨링 부록과 주가 예측 프로젝트가 있습니다.

### 미니 실습

`실습/` 폴더 이름 끝의 숫자는 함께 보는 노트북 번호입니다.

| 폴더 | 과제 |
|---|---|
| `실습/P11_사이클타임경보-4` | 사이클타임 경보가 헛울리지 않게 하기 |
| `실습/P09_팬모터고장경보-5` | 팬 모터 24시간 내 고장 경보 |
| `실습/자전거대여LSTM-5` | 자전거 대여 혼잡을 LSTM으로 예측 |
| `실습/부품사진OKNG-7` | 부품 사진 OK/NG 판정 |
| `실습/강판결함탐지-9` | 강판의 관통 구멍과 오목 자국 탐지 |
| `실습/P02_점검일지유사사례-11` | 점검일지에서 비슷한 고장 사례 찾기 |

## 실습 환경 준비

**Python 3.12 기반 Conda 가상환경**에서 진행합니다.

### 1. Anaconda 설치

운영체제에 맞는 Anaconda를 설치합니다.  
https://www.anaconda.com/download/success

### 2. 가상환경 만들기

Windows는 **Anaconda Prompt**, macOS와 Linux는 터미널에서 실행합니다.

```bash
conda create -n deep_learning python=3.12
conda activate deep_learning
```

### 3. 패키지 설치

이 저장소 폴더로 이동한 뒤 설치합니다.

Windows에서 NVIDIA GPU를 쓰려면 GPU용 PyTorch를 **먼저** 설치합니다.  
[PyTorch 설치 페이지](https://pytorch.org/get-started/locally/)에서 내 PC에 맞는 명령을 골라 실행합니다.  
GPU가 없으면 이 단계를 건너뜁니다. CPU로도 실행되지만 이미지 학습(6~9번)은 오래 걸립니다.

```bash
pip install -r requirements.txt
```

### 4. VS Code에서 열기

VS Code가 없으면 https://code.visualstudio.com/ 에서 설치하고, 확장 프로그램 **Python**과 **Jupyter**를 추가합니다.  
VS Code에서 이 폴더를 열고, 노트북 오른쪽 위의 커널을 `deep_learning` 환경으로 선택합니다.

## 데이터

| 데이터 | 받는 방법 |
|---|---|
| 표·시계열 데이터 | 저장소의 `data/`에 들어 있습니다 |
| 용접·금속 표면 사진 (약 190MB) | 6~9번 노트북의 "데이터 내려받기" 셀을 실행하면 `data/`에 받아집니다 |

사진을 직접 받는 방법과 데이터 출처는 [data/README.md](data/README.md)에 있습니다.

## 폴더 구성

| 경로 | 내용 |
|---|---|
| `data/` | 수업 데이터 |
| `image/` | 노트북에 들어가는 그림 |
| `실습/` | 미니 실습. 폴더마다 노트북과 그림이 함께 있습니다 |
| `추가학습/` | 부록과 추가 프로젝트 |
| `outputs/`, `runs/` | 실행하면 생기는 결과. 커밋하지 않습니다 |

## 제작

- 제작자: 김민수
- 문의: rlaalstn1504@naver.com
