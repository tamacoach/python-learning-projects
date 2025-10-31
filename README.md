# Python 학습 프로젝트

클로드 코드와 함께 Python을 배우며 만든 프로젝트 모음입니다.

## 프로젝트 목록

### 초급 프로젝트

1. **hello.py** - Hello World 프로그램
   - 기본 입출력 학습
   - 사용자 이름을 입력받아 인사

2. **calculator.py** - 사칙연산 계산기
   - 덧셈, 뺄셈, 곱셈, 나눗셈
   - 예외 처리 및 입력 검증

3. **guess_game.py** - 숫자 맞추기 게임
   - 랜덤 숫자 생성
   - 난이도 선택 기능 (쉬움/보통/어려움)
   - 힌트 제공 및 시도 횟수 제한

4. **todo_app.py** - TODO 리스트 앱
   - 할 일 추가/완료/삭제
   - JSON 파일로 데이터 저장
   - 프로그램 재시작 시 데이터 유지

### 중급 프로젝트

5. **web_scraper.py** - 웹 스크래퍼
   - quotes.toscrape.com에서 명언 수집
   - BeautifulSoup4를 사용한 HTML 파싱
   - JSON, CSV 형식으로 데이터 저장
   - 타임스탬프 기반 파일명

## 필요한 라이브러리

```bash
pip install requests beautifulsoup4
```

## 실행 방법

각 프로그램을 실행하려면:

```bash
python [프로그램명].py
```

예시:
```bash
python calculator.py
python web_scraper.py
```

## 학습 내용

- Python 기본 문법
- 함수와 클래스
- 파일 입출력 (JSON, CSV)
- 외부 라이브러리 사용
- 웹 스크래핑
- 예외 처리
- Git 버전 관리
