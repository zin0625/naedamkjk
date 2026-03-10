// public/script.js: 프론트엔드 비즈니스 로직 처리 및 API 연동 제어

let isAppInitialized = false;

// KaTeX auto-render script onload 콜백 함수 (index.html에서 지정)
function initApp() {
    isAppInitialized = true;
    console.log("KaTeX 수식 렌더러가 올바르게 로드되었습니다.");
}

document.addEventListener('DOMContentLoaded', () => {
    // DOM Element 매핑
    const form = document.getElementById('calc-form');
    const submitBtn = document.getElementById('submit-btn');
    const spinner = document.getElementById('loading-spinner');
    const btnText = document.querySelector('.btn-text');
    const resultPanel = document.getElementById('result-panel');
    
    // 결과 출력을 위한 DOM 영역 매핑 (카드)
    const resResult = document.getElementById('res-result');
    const resConcept = document.getElementById('res-concept');
    const resExplanation = document.getElementById('res-explanation');
    const resSimilar = document.getElementById('res-similar');

    // 이벤트 리스너: 사용자의 폼 제출(버튼 클릭/엔터) 시 동작
    form.addEventListener('submit', async (e) => {
        // 새로고침 방지
        e.preventDefault();
        
        // 1. 사용자 입력값 가져오기
        const expression = document.getElementById('expression').value.trim();
        const levelElement = document.querySelector('input[name="level"]:checked');
        
        if (!expression) {
            alert("수식이나 질문을 입력해주세요.");
            return;
        }

        const level = levelElement ? levelElement.value : "중학생";

        // 2. UI 상태 변경 (요청 중, 마이크로 애니메이션 등)
        submitBtn.disabled = true;                // 중복 클릭 방지
        btnText.textContent = 'AI 응답 대기 중...';
        spinner.classList.remove('class-hidden'); // 로딩 스피너 활성화
        resultPanel.classList.add('class-hidden'); // 이전 결과 숨김

        try {
            // 3. Backend API 통신 (Fetch)
            const response = await fetch('http://127.0.0.1:5000/api/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ 
                    expression: expression, 
                    level: level 
                })
            });

            // 응답 실패 처리
            if (!response.ok) {
                throw new Error(`서버가 응답하지 않습니다. (상태 코드: ${response.status})`);
            }

            const data = await response.json();
            
            // AI 연동 실패 등 자체 에러 코드 처리
            if (data.error) {
                throw new Error(data.error);
            }

            // 4. 결과 DOM에 데이터 바인딩
            resResult.textContent = data.result || '결과를 분석할 수 없습니다.';
            resConcept.textContent = data.concept || '개념 설명이 누락되었습니다.';
            resExplanation.textContent = data.explanation || '상세 풀이가 제공되지 않았습니다.';
            resSimilar.textContent = data.similar_problem || '추천할 유사 문제가 없습니다.';

            // 5. 결과 화면 (Result Viewer) 표시 애니메이션 동작
            resultPanel.classList.remove('class-hidden');

            // 6. KaTeX 라이브러리를 이용하여 복잡한 텍스트 형태 수식을 깔끔한 그래픽 수학 기호로 렌더링
            if (isAppInitialized && window.renderMathInElement) {
                renderMathInElement(resultPanel, {
                    delimiters: [
                        {left: '$$', right: '$$', display: true},  // 블록 수식
                        {left: '$', right: '$', display: false},   // 인라인 수식
                        {left: '\\(', right: '\\)', display: false},
                        {left: '\\[', right: '\\]', display: true}
                    ],
                    throwOnError: false // 렌더링 에러가 발생하더라도 앱 크래시 방지
                });
            }

        } catch (error) {
            console.error(error);
            alert(`오류가 발생했습니다: ${error.message}\n로컬 확인 시 백엔드 컨테이너가 켜져 있는지 확인해주세요.`);
        } finally {
            // 7. UI 상태 초기화
            submitBtn.disabled = false;
            btnText.textContent = '결과 확인';
            spinner.classList.add('class-hidden');
        }
    });
});
