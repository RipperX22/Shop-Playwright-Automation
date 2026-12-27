🛒 Shop - 웹 UI 자동화 테스트 프로젝트
1. 프로젝트 소개

Python, Pytest, Playwright를 활용한 웹 UI 자동화 테스트 프로젝트입니다.

쇼핑몰 웹사이트의 주요 기능인 로그인, 상품 목록 조회, 장바구니 관리, 상품 정렬 기능을 자동화하여 검증합니다.

본 프로젝트는 테스트 자동화 역량 향상과 Page Object Model(POM) 패턴 적용을 목적으로 진행했습니다.

2. 기술 스택
Language: Python 3.13
Automation Tool: Playwright
Test Framework: Pytest
Browser: Chromium
Report: Pytest-HTML
Version Control: Git, GitHub
3. 프로젝트 구조
text
Shop/
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_screenshot_capture.py
├── test_data/
│   └── users.py
├── utils/
│   └── config.py
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md

4. 테스트 수행 항목
4-1. 로그인 테스트 (3개)
로그인 페이지 정상 표시 확인
올바른 계정 정보로 로그인 성공 확인
잘못된 계정 정보 입력 시 로그인 실패 확인
4-2. 상품 및 장바구니 테스트 (6개)
상품 목록 정상 표시 확인
상품 가격 확인
상품 장바구니 추가 확인
장바구니 상품 삭제 확인
상품명 오름차순 정렬 확인
상품 가격 오름차순 정렬 확인
4-3. 스크린샷 테스트 (1개)
테스트 실패 시 스크린샷 저장 기능 확인
5. 프로젝트 실행 방법
5-1. 저장소 복제
bash
git clone https://github.com/RipperX22/Shop-Playwright-Automation.git

5-2. 프로젝트 폴더 이동
bash
cd Shop-Playwright-Automation

5-3. 가상환경 생성
bash
python -m venv .venv

5-4. 가상환경 활성화 (Windows)
powershell
.venv\Scripts\Activate.ps1

5-5. 라이브러리 설치
bash
pip install -r requirements.txt

5-6. Chromium 브라우저 설치
bash
playwright install chromium

6. 테스트 실행 방법

전체 테스트 실행:

bash
pytest -v


로그인 테스트 실행:

bash
pytest tests/test_login.py -v


상품 테스트 실행:

bash
pytest tests/test_inventory.py -v


HTML 테스트 보고서 생성:

bash
pytest -v --html=reports/report.html --self-contained-html

7. 테스트 결과
테스트 구분	결과
로그인 테스트	3개 통과
상품 및 장바구니 테스트	6개 통과
전체 기능 테스트	9개 통과
스크린샷 테스트	의도적 실패 1개

전체 테스트 실행 결과:

Passed: 9
Failed: 1

※ 스크린샷 테스트는 실패 화면 저장 기능을 검증하기 위해 잘못된 페이지 제목을 의도적으로 설정한 테스트입니다.

8. 주요 학습 내용
Python 기반 테스트 자동화
Pytest를 활용한 테스트 케이스 작성
Playwright를 활용한 브라우저 자동화
Page Object Model(POM) 패턴 적용
웹 요소 탐색 및 검증
Assertion을 활용한 테스트 결과 검증
테스트 실패 시 스크린샷 자동 저장
Git 및 GitHub를 활용한 버전 관리
9. GitHub

프로젝트 저장소:

https://github.com/RipperX22/Shop-Playwright-Automation