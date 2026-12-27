Shop - Playwright E-commerce Test Automation

온라인 쇼핑몰 웹 애플리케이션을 대상으로 한 Python 기반 웹 UI 자동화 테스트 프로젝트입니다.

Playwright와 Pytest를 활용하여 쇼핑몰의 주요 기능을 자동으로 검증하고, GitHub Actions를 통해 CI 환경에서 테스트를 자동 실행하도록 구성했습니다.

프로젝트 소개
프로젝트명: Shop Playwright Automation
목적: 쇼핑몰 주요 기능의 자동화 테스트 및 회귀 테스트 환경 구축
언어: Python 3.13
테스트 프레임워크: Pytest
브라우저 자동화: Playwright
CI: GitHub Actions
기술 스택
기술	용도
Python	테스트 코드 작성
Playwright	웹 브라우저 자동화
Pytest	테스트 실행 및 관리
pytest-html	HTML 테스트 리포트
Git / GitHub	버전 관리 및 코드 저장
GitHub Actions	CI 자동 테스트
주요 테스트 기능

총 10개의 테스트 케이스를 구성했습니다.

Inventory Tests
상품 목록 표시 확인
상품 가격 확인
장바구니 상품 추가
장바구니 상품 삭제
상품명 오름차순 정렬
가격 오름차순 정렬
Login Tests
로그인 페이지 표시 확인
정상 로그인 검증
잘못된 로그인 정보 검증
Screenshot Test
테스트 실패 시 스크린샷 저장 기능 검증
프로젝트 구조
text
Shop/
│
├── .github/
│   └── workflows/
│       └── pytest.yml
│
├── pages/
├── tests/
│   ├── test_inventory.py
│   ├── test_login.py
│   └── test_screenshot_capture.py
│
├── test_data/
├── utils/
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md

테스트 실행 방법
1. 저장소 복제
bash
git clone https://github.com/RipperX22/Shop-Playwright-Automation.git
cd Shop-Playwright-Automation

2. 가상환경 생성 및 활성화
bash
python -m venv .venv


Windows:

powershell
.venv\Scripts\Activate.ps1

3. 라이브러리 설치
bash
pip install -r requirements.txt

4. Playwright 브라우저 설치
bash
python -m playwright install chromium

5. 테스트 실행
bash
pytest -v

GitHub Actions CI

GitHub Actions를 활용하여 자동 테스트 환경을 구축했습니다.

다음 이벤트에서 자동으로 테스트가 실행됩니다.

main 브랜치에 코드 Push
main 브랜치를 대상으로 Pull Request 생성

CI 실행 과정:

GitHub 저장소 코드 체크아웃
Python 환경 설정
테스트 라이브러리 설치
Chromium 브라우저 설치
Pytest 자동 실행
HTML 테스트 리포트 업로드
실패 스크린샷 아티팩트 업로드
테스트 결과
총 테스트 케이스: 10개
로컬 테스트: 9개 통과, 1개 의도적 실패 테스트
GitHub Actions: 워크플로 성공 확인

※ 스크린샷 테스트는 실패 시 캡처 기능을 검증하기 위해 잘못된 페이지 제목을 기대하도록 작성한 테스트입니다.

프로젝트를 통해 학습한 내용
Python 기반 웹 UI 자동화 테스트 작성
Playwright를 활용한 브라우저 제어
Pytest Fixture 및 테스트 구조 이해
페이지 객체 모델(POM) 기반 코드 구성
테스트 실패 시 스크린샷 수집
Git 및 GitHub를 활용한 버전 관리
GitHub Actions를 이용한 CI 자동화
Repository

https://github.com/RipperX22/Shop-Playwright-Automation