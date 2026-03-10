# 🧮 AI 학습용 공학계산기 (Educational AI Scientific Calculator)

이 프로젝트는 수학 학습자(초등학생~대학생)에게 단순한 연산 결과만을 도출하는 것이 아닌, **개념 설명 및 단계적 풀이 과정, 유사 추천 문제**를 제공하는 지능형 학습 보조 도구입니다. 백엔드는 **Python(Flask)** 으로 구축되었으며 AI 엔진은 **Groq LLM API**를 활용하고, 최종 결과물은 **Vercel** 서버리스 환경에 배포되도록 설계되었습니다.

---

## 📅 프로젝트 배포 및 실행 안내 (Integration & Deployment)

본 가이드는 PRD 문서의 **4단계: 통합 및 배포 (Sprint 4)** 를 위해 작성된 구동 매뉴얼입니다.

### 1단계: 로컬 테스트 환경 세팅 (Local Development)

#### 1.1 필수 소프트웨어 준비
- [Python 3.9+](https://www.python.org/downloads/) 설치
- Git 설치 (버전 관리용)
- *Groq API Key* 발급 (`https://console.groq.com/`)

#### 1.2 소스코드 가져오기 및 패키지 설치
1. VScode 등 에디터에서 프로젝트 루트 뷰어(`/d/WORKSPACE/NDPROJECT`) 실행
2. 가상 환경 설정 및 패키지(Flask, Groq API 등) 의존성 설치 (Windows PowerShell 기준)
```powershell
# 프로젝트 폴더로 이동 후 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows)
.\venv\Scripts\activate

# Backend 의존 라이브러리 설치
pip install -r api/requirements.txt
```

#### 1.3 환경 변수 설정
프로젝트 최상단 루트에 존재하는 `.env` 파일을 찾은 뒤, `GROQ_API_KEY` 값을 입력합니다.

#### 1.4 로컬 서버 실행 (Local Serve)
파이썬 백엔드 플라스크 서버를 직접 구동합니다.
```powershell
python api/index.py
```
> 로컬 터미널에서 `Running on http://127.0.0.1:5000` 문구가 출력되면 정상 동작 중입니다.

#### 1.5 클라이언트(UI) 테스팅
`public/index.html` 파일을 웹 브라우저에서 직접 열 거나, VScode 확장의 'Live Server' 등을 이용해 열어봅니다. 웹 화면(UI)의 폼에 수학/공학 수식을 입력하고 로컬 백엔드로의 데이터 교류(Fetch) 및 정답 파싱 여부를 확인합니다.

---

### 2단계: 실 배포 전 Git Repository 형상 관리 (Git Commit)

이 프로젝트는 단일 레포지토리(Monorepo) 체제로 구성되어 있으며 보안상 `.env` 파일은 절대 퍼블릭 저장소에 올라가선 안 됩니다(현재 `.gitignore` 적용 완료). 

Github 등의 형상관리 툴로 저장 및 푸시하는 절차는 다음과 같습니다.
```powershell
git init
git add .
git commit -m "Feat: AI 맞춤형 공학계산기 1~4 단계 전체 프로젝트 셋업 및 병합 완료"
git branch -M main
# (생성해둔 GitHub 저장소 주소 입력)
git remote add origin [YOUR_GITHUB_REPO_URL] 
git push -u origin main
```

---

### 3단계: Vercel Production 도메인 배포 (Deploy to Vercel)

`vercel.json`에 정의된 라우팅 규칙 대로 프론트엔드와 백엔드가 Vercel의 서버리스 환경 하에서 하나로 통합되어 배포됩니다. 

1. **Vercel 로그인**: `https://vercel.com/`
2. **리포지토리 연동**: "Add New Project" 후, 방금 위에서 업로드한 Github 저장소를 선택(Import)합니다.
3. **환경 변수 세팅 (중요!)**: 
   - Vercel 배포 세팅 단계 중앙에 위치한 `Environment Variables` 항목을 펼칩니다.
   - Name: `GROQ_API_KEY`
   - Value: (본인의 발급 받은 Groq 실제 API Key 값 입력)
   - Add 버튼을 눌러 추가합니다. 
4. **빌드(Deploy)**: Deploy를 누르고 기다립니다. Python 의존성 설치, 서버리스 빌딩, 정적 Assets 컨테이너 맵핑이 약 1~2분 뒤 완료됩니다.
5. Vercel이 부여해준 최종 프로덕션 브라우저 도메인으로 접속하여 서비스를 공식적으로 런칭하고 사용합니다.

---

*본 설명서는 제품 요구사항 정의서(PRD)의 Sprint 4 단계 최종 점검과 무중단 배포를 위한 기초 가이드라인입니다. 필요 시 추후 단계 (Future Scope) 진행 시 업데이트 바랍니다.*
