# CycleGAN

PyTorch를 활용한 CycleGAN 이미지 변환 프로젝트입니다.

## 프로젝트 소개

CycleGAN은 서로 짝지어지지 않은 이미지 데이터를 이용하여
두 이미지 도메인 사이의 변환을 학습하는 모델입니다.

이 프로젝트에서는 사과와 오렌지 이미지 간의 변환을 수행합니다.

## 프로젝트 구조

- cyclegan.ipynb: CycleGAN 모델 구현 및 학습
- dataset.py: 이미지 데이터셋 처리
- image_apple2orange/: 학습 결과 이미지

## 사용 기술

- Python
- PyTorch
- Torchvision
- NumPy
- Pillow
- Matplotlib

## 실행 방법

1. 필요한 라이브러리를 설치합니다: `pip install torch torchvision numpy pillow matplotlib tqdm jupyter`
2. 사과 이미지를 `data/apple2orange/apple2orange/trainA`에, 오렌지 이미지를 `data/apple2orange/apple2orange/trainB`에 준비합니다.
3. Jupyter에서 `cyclegan.ipynb`를 열고 셀을 순서대로 실행합니다.
4. 학습 중 생성된 샘플 이미지는 `images/` 폴더에서 확인합니다.
