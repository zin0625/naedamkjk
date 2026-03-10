# 제품 요구사항 정의서 (PRD: Product Requirements Document)

**제품명:** AI 학습용 공학계산기 (Educational AI Scientific Calculator)

---

## 1. 개요 (Overview)
### 1.1. 목적 (Purpose)
본 문서는 단순한 수식 계산을 넘어, 사용자가 입력한 수학 문제나 수식에 대해 결과뿐만 아니라 핵심 개념, 단계별 풀이, 유사 문제를 사용자의 학력 수준에 맞춰 제공하는 'AI 학습용 공학계산기'의 제품 요구사항을 정의합니다.

### 1.2. 제품 비전 (Product Vision)
수학 학습자들이 자신의 수준에 맞는 맞춤형 설명을 제공받음으로써, 단순한 정답 확인을 넘어 수학적 원리를 완벽하게 이해할 수 있도록 돕는 지능형 학습 보조 도구가 되는 것을 목표로 합니다.

## 2. 대상 사용자 (Target Audience)
* **초등학생**: 직관적이고 쉬운 용어, 매우 기초적인 수준의 원리 설명이 필요한 사용자
* **중학생**: 중등 교과 과정과 연계된 상세한 개념 풀이 및 단계별 이해가 필요한 사용자
* **고등학생**: 수능 및 내신 대비를 위한 심화 개념 및 논리적 접근 과정이 필요한 사용자
* **대학생**: 전공 수준의 수학적 증명 및 매우 깊이 있는 원리 이해가 필요한 사용자

## 3. 기능적 요구사항 (Functional Requirements)
### 3.1. 입력 및 컨트롤 (Input & Control)
* **수식/질문 입력**: 사용자는 텍스트 필드를 통해 수학 수식이나 질문을 자유롭게 입력할 수 있어야 합니다.
* **난이도 선택**: 사용자는 4가지 학력 수준 (초/중/고/대) 중 하나를 선택할 수 있어야 합니다.
* **요청 실행**: '결과 확인' 또는 '변환 처리' 버튼을 클릭하여 연산 및 AI 처리를 시작할 수 있어야 합니다.

### 3.2. AI 맞춤형 학습 콘텐츠 제공 (Groq AI 연동)
* **기본 연산 결과**: 입력된 수식에 대한 정확한 수학적/공학적 결과값을 도출해야 합니다.
* **핵심 개념 (Core Concepts)**: 문제 해결에 사용된 수학적 원리 및 공식을 요약하여 제공해야 합니다.
* **상세 설명 (Step-by-step Solution)**: 사용자가 이해하기 쉬운 형태로 단계별 풀이 과정(Step-by-step)을 제공해야 합니다.
* **유사 문제 (Practice Problems)**: 학습 내용과 동일하거나 유사한 원리를 적용하여 풀어볼 수 있는 문제를 1개 이상 추천해야 합니다.
* **수준별 맞춤 어투(Persona) 변환**: 선택된 난이도에 맞춰 Groq API를 호출하여 그에 맞는 설명 수준과 말투로 콘텐츠를 변환해야 합니다. (예: 초등학생은 친근하고 다정한 말투, 대학생은 논리적이고 전문적인 말투)

## 4. 비기능적 요구사항 (Non-Functional Requirements)
* **응답 성능 (Performance)**: AI (Groq API) 호출 시 발생하는 대기 시간을 고려하여, 처리 중임을 알리는 UI(예: 로딩 스피너)를 제공해야 합니다.
* **크로스 브라우징 및 반응형 (Usability / Accessibility)**: 다양한 디바이스(PC, 태블릿, 모바일)의 브라우저에서 원활하게 동작하고 화면 크기에 맞게 UI가 조정되어야 합니다.
* **확장성 (Scalability)**: Vercel 서버리스 호스팅 환경을 채택하여 향후 사용자 트래픽의 증가에 유연하게 대응할 수 있어야 합니다.

## 5. 시스템 아키텍처 및 기술 스택 (Architecture & Tech Stack)
### 5.1. 기술 스택
* **Frontend**: HTML5, Vanilla JavaScript, CSS3
* **Backend**: Python 3.x, Flask
* **AI Engine**: Groq AI API (초고속 대규모 언어 모델 API)
* **Infrastructure**: Vercel (프론트엔드 호스팅 및 백엔드 Serverless 함수 지원)
* **Version Control**: Git, GitHub

### 5.2. 애플리케이션 워크플로우 (Application Flow)
1. **[사용자]** 프론트엔드 접속 -> 수식 및 난이도 입력 -> 변환 처리 버튼 클릭
2. **[Frontend -> Backend]** JavaScript Fetch API를 사용하여 Flask 백엔드 서버로 REST API 통신(데이터 전송)
3. **[Backend -> Groq API]** Flask 서버는 전달받은 수식과 난이도를 조합하여 프롬프트를 구성, Groq API 호출
4. **[Groq API -> Backend]** AI가 커스텀 프롬프트를 기반으로 '개념/상세해설/유사문제'를 포함한 마크다운/텍스트 포맷을 반환
5. **[Backend -> Frontend]** Flask 서버에서 JSON 형태로 가공하여 프론트엔드에 응답
6. **[Frontend / UI]** 전달받은 결과 데이터를 HTML 요소에 파싱하여 화면에 출력

### 5.3. 프로젝트 구조 (Project Structure)
Vercel 배포 시, Frontend 정적 파일과 Backend(Python Serverless API)를 하나의 저장소에 함께 구성하는 구조를 따릅니다.

```text
project-root/
│
├── api/                   # Backend (Vercel Serverless Functions)
│   ├── index.py           # Flask 애플리케이션 및 메인 라우팅 (API Endpoint)
│   ├── ai_service.py      # Groq API 호출 및 프롬프트 변환 로직 모듈
│   └── requirements.txt   # 파이썬 의존성 패키지 목록 (Flask, groq 등)
│
├── public/                # Frontend (정적 웹 리소스)
│   ├── index.html         # 메인 애플리케이션 화면 UI
│   ├── style.css          # 화면 스타일링 스크립트
│   └── script.js          # 클라이언트 API 호출(fetch) 및 DOM 제어 스크립트
│
├── vercel.json            # Vercel 빌드/배포 환경 및 라우팅 설정 파일
├── .env                   # 로컬 환경 변수 (Groq API 키 보관 등)
└── README.md              # 프로젝트 구동 및 사용 설명서
```
## 6. 화면 설계 및 디자인 스타일 (UI/UX Design & Style Guidelines)
### 6.1. 디자인 컨셉 (Design Concept)
* **모던 & 심플 (Modern & Simple)**: 불필요한 장식을 배제하고 학습에 집중할 수 있는 깨끗하고 직관적인 레이아웃
* **사용자 친화적 조작 (User-Friendly)**: 대상 연령층(초등학생~대학생) 누구나 쉽게 사용할 수 있는 명확한 버튼과 입력 인터페이스

### 6.2. 주요 화면 구성 (Layout Components)
* **헤더 (Header)**: 앱 타이틀("AI 학습용 공학계산기") 및 간단한 안내 문구 배치
* **입력 및 제어부 (Input & Control Panel)**:
  * **학력 수준 선택기**: [초등학생], [중학생], [고등학생], [대학생] 4가지 옵션을 탭(Tab) 또는 버튼 그룹 형태로 배치하여 직관적 선택 가능 (선택된 옵션은 시각적으로 강조)
  * **수식 입력 창**: 수식 및 질문을 편리하게 작성할 수 있는 여유로운 크기의 입력 폼(Textarea 등) 제공
  * **실행 버튼 ('결과 확인')**: 사용자가 액션을 유도받기 쉽도록 눈에 띄는 Primary 버튼 디자인 적용
* **결과 출력부 (Result Viewer)**:
  * AI 호출 후 반환된 데이터(계산 결과, 핵심 개념, 상세 설명, 유사 문제)를 각각의 시각적 카드(Card) 섹션으로 분리하여 가독성 확보
  * 복잡한 수학 수식이 텍스트로 깨지지 않도록 수식 렌더링 라이브러리(MathJax 또는 KaTeX)를 활용한 깔끔한 출력 지원

### 6.3. 스타일 및 CSS 가이드 (Styling & CSS Guide)
* **색상 팔레트 (Color Palette)**:
  * 배경: 눈의 피로를 최소화하는 부드러운 화이트 톤 또는 연한 파스텔 배경
  * 포인트 색상(Primary): 신뢰감을 주는 블루 계열 또는 긍정적인 그린 계열을 사용하여 주요 버튼 및 강조 텍스트에 적용
* **타이포그래피 (Typography)**: 
  * 가독성이 뛰어난 모던 산세리프 폰트(예: Pretendard, Noto Sans KR 등) 적용
* **반응형 웹 (Responsive Web)**:
  * 모바일 기기에서의 접근성도 고려하여 스마트폰, 태블릿, 데스크톱 화면 비율에 맞게 레이아웃이 유동적으로 변환되도록 CSS Media Queries 적용
* **애니메이션 (Micro-interactions)**:
  * 버튼 호버(Hover) 효과, 결과 대기 시의 로딩 스피너(Loading Spinner) 등을 부드럽게 구현하여 사용자 경험 향상

## 7. 릴리즈 계획 (Release Plan)
* **1단계: 환경 설정 및 API 연동** (완료 목표: Sprint 1)
* **2단계: 프론트엔드 UI 개발** (완료 목표: Sprint 2)
* **3단계: 백엔드 로직 구현** (완료 목표: Sprint 3)
* **4단계: 통합 및 배포** (완료 목표: Sprint 4)
