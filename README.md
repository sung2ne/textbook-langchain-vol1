# 깊이 파는 LangChain과 생성형 AI 1권 - 실습 코드

[iBetter Books 교재](https://text.ibetter.kr/langchain-vol1)의 실습 코드 저장소입니다. 본문의 코드 블록을 그대로 모아 만들었습니다(2026-11-28 본문 기준).

Ollama와 LangChain으로 시작하는 생성형 AI 입문서로, 로컬 LLM 실행부터 체인 구성, 메모리, 웹 연동, 문서 처리까지 단계별로 학습합니다.

## 사용 방법

각 브랜치에는 해당 챕터까지의 코드가 누적 적용되어 있습니다. 예제 파일은 `main` 브랜치가 아니라 장별 브랜치에 있으므로, 먼저 원하는 브랜치로 이동합니다.

```bash
# 저장소 클론
git clone https://github.com/sung2ne/textbook-langchain-vol1.git
cd textbook-langchain-vol1

# 원하는 챕터로 이동
git checkout part05/chapter-02   # PART 05의 02장까지 완성된 코드

# 가상환경 생성 및 활성화 (Python 3.12로 만드는 명령은 PART 01 Ch 02)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 의존성 설치 (이 책의 기준 판으로 고정되어 있습니다)
pip install -r requirements.txt

# 예제 실행 (브랜치 안의 partNN/chNN 폴더에 있습니다)
python part05/ch02/example_01.py
```

`requirements.txt`는 PART 00 Ch 04의 고정 설치 명령과 같은 판(`langchain==1.5.2`, `langchain-core==1.8.5`, `langchain-community==0.4.2`, `langchain-ollama==1.2.0`, `langchain-text-splitters==1.2.0`, `langchain-openai==1.8.5`, `"sqlalchemy[asyncio]==2.1.9"`)에 예제가 쓰는 패키지를 본문의 판 그대로 더한 것입니다. 이 책은 Python 3.12로 코드를 검증했습니다.

## 폴더와 파일 규칙

| 무엇 | 어디에 |
|------|--------|
| 본문이 파일 이름을 붙이지 않은 코드 블록 | `partNN/chNN/example_NN.py` (장 안에서 본문 순서대로 번호. 한 줄짜리 조각은 넣지 않습니다) |
| 본문이 이름을 붙인 파일 (`hello_langchain.py`, `chatbot.py`, `products.csv` 등) | 그 장 폴더에 같은 이름으로 |
| PART 08·09 상품 비교 챗봇 | 장 폴더마다 그 장까지의 프로젝트 파일 전체 (`part08/ch05/main.py`, `part09/ch01/src/product_compare/`) |

- 파일을 읽거나 쓰는 예제는 그 장 폴더로 이동해 실행합니다(예: `cd part07/ch03 && python example_01.py`). 본문이 내용을 싣지 않은 입력 파일(`example.txt`, `document.pdf` 등)은 직접 준비합니다.
- PART 08 챗봇은 `cd part08/ch05 && python main.py`로 실행합니다. PART 09 Ch 01부터는 `src/product_compare/` 패키지 구조라 그 장 폴더에서 `pip install -e .`로 설치한 뒤 `product-compare`로 실행합니다. 웹 UI는 Ch 02부터 같은 폴더에서 `streamlit run app.py`로 띄웁니다.
- 한 장 안에서 파일을 바꿔 가는 곳은 장이 끝난 상태만 들어 있습니다. PART 08 Ch 02의 `scraper.py`는 마지막 `(전체)` 판이라, 그 앞에서 함수판 `scraper.py`를 쓰던 예제는 그대로는 실행되지 않습니다.
- 예제 중에는 앞 블록에 이어서 실행하는 조각도 있습니다. 본문의 설명을 함께 봅니다.

## 브랜치 목록

PART 00부터 PART 10까지 챕터별로 총 **37개** 브랜치가 제공됩니다.

> PART 00과 PART 01은 소개와 환경 설정 챕터라 코드가 있는 장만 브랜치가 있습니다. PART 00은 01장(OpenAI API와 LangChain 호출 비교), PART 01은 05장(OpenAI API 키 설정)입니다. PART 02부터 본격적인 LangChain 코드가 시작됩니다.

### PART 00. 들어가기

| 브랜치 | 내용 |
|--------|------|
| `part00/chapter-01` | 이 책에 대하여 |

### PART 01. 개발 환경 준비

| 브랜치 | 내용 |
|--------|------|
| `part01/chapter-05` | OpenAI API 키 설정 |

### PART 02. LLM의 세계로

| 브랜치 | 내용 |
|--------|------|
| `part02/chapter-02` | 토큰과 컨텍스트 |
| `part02/chapter-03` | 프롬프트의 기초 |
| `part02/chapter-04` | 모델 비교 |

### PART 03. LangChain 첫걸음

| 브랜치 | 내용 |
|--------|------|
| `part03/chapter-01` | LangChain 설치 |
| `part03/chapter-02` | 메시지와 시스템 프롬프트 |
| `part03/chapter-03` | 프롬프트 템플릿 |
| `part03/chapter-04` | 출력 파서 |

### PART 04. 체인의 세계

| 브랜치 | 내용 |
|--------|------|
| `part04/chapter-01` | LCEL 소개 |
| `part04/chapter-02` | Runnable 활용 |
| `part04/chapter-03` | 조건부 분기 |
| `part04/chapter-04` | 실용적인 체인 예시 |

### PART 05. 메모리와 대화

| 브랜치 | 내용 |
|--------|------|
| `part05/chapter-01` | 대화 기록 관리 |
| `part05/chapter-02` | ChatMessageHistory |
| `part05/chapter-03` | 메모리 전략 |
| `part05/chapter-04` | 챗봇 만들기 |

### PART 06. 웹과 연결하기

| 브랜치 | 내용 |
|--------|------|
| `part06/chapter-01` | 웹 페이지 가져오기 |
| `part06/chapter-02` | API 연동 |
| `part06/chapter-03` | 문서 처리 |
| `part06/chapter-04` | 실시간 정보 챗봇 |

### PART 07. 데이터와 연결하기

| 브랜치 | 내용 |
|--------|------|
| `part07/chapter-01` | 파일 로더 |
| `part07/chapter-02` | 문서 QA |
| `part07/chapter-03` | CSV와 구조화 데이터 |
| `part07/chapter-04` | 파일 기반 지식 베이스 |

### PART 08. 첫 번째 프로젝트

| 브랜치 | 내용 |
|--------|------|
| `part08/chapter-01` | 프로젝트 구조 |
| `part08/chapter-02` | 상품 정보 추출 |
| `part08/chapter-03` | 상품 분석 체인 |
| `part08/chapter-04` | 대화형 인터페이스 |
| `part08/chapter-05` | 프로젝트 완성 |

### PART 09. 배포와 운영

| 브랜치 | 내용 |
|--------|------|
| `part09/chapter-01` | CLI 도구 패키징 |
| `part09/chapter-02` | Streamlit 웹 UI |
| `part09/chapter-03` | 로깅과 모니터링 |
| `part09/chapter-04` | 성능 최적화 |

### PART 10. 다음 단계

| 브랜치 | 내용 |
|--------|------|
| `part10/chapter-01` | 1권 정리 |
| `part10/chapter-02` | 2권 미리보기 |
| `part10/chapter-03` | 학습 리소스 |

## 기술 스택

- **언어**: Python 3.11 이상 (3.12로 검증)
- **LLM 프레임워크**: LangChain 1.5.2 (`langchain-core` 1.8.5)
- **로컬 LLM**: Ollama (`llama3.2`)
- **클라우드 LLM(선택)**: OpenAI (모델 ID는 환경 변수 `OPENAI_MODEL`, 기본값 `gpt-6-luna`)
- **웹 UI**: Streamlit 1.67.0
- **문서 처리**: pypdf, BeautifulSoup4

## 실행 준비

```bash
# OpenAI API 키 설정 (필요한 경우, PART 01 Ch 05)
cp .env.example .env
# .env 파일에 OPENAI_API_KEY 입력

# Ollama 설치 후 모델 다운로드 (PART 01 Ch 03)
ollama pull llama3.2
```

## 라이선스

이 저장소는 [깊이 파는 LangChain과 생성형 AI 1권](https://text.ibetter.kr/langchain-vol1) 교재의 실습 코드입니다.
