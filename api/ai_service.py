import os
import json
import re
from groq import Groq

def get_groq_client():
    """Groq API 클라이언트의 초기화 및 환경 변수 검증"""
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY 환경 변수가 .env에 설정되지 않았습니다.")
    return Groq(api_key=api_key)

def generate_learning_content(expression: str, level: str) -> dict:
    """
    사용자의 입력 수식/질문을 Groq LLM으로 분석하고 지정된 형식의 JSON 데이터를 반환합니다.
    - level 변수에 따라 다채로운 학습 톤(페르소나) 반영
    - 프론트엔드 KaTeX 렌더링 호환성 유지 
    - AI가 반환한 응답이 순수 JSON이 아닐 경우 정규식을 통한 코드블록 추출(Fallback)
    """
    client = get_groq_client()
    
    # 학력 수준별 시스템 프롬프트(Persona) 및 KaTeX 출력 제어 가이드 향상
    personas = {
        "초등학생": "너는 초등학생에게 수학을 아주 친절하고 다정하게 가르쳐주는 선생님이야. 복잡한 기호($ 기호 등)는 절대 사용하지 말고, 평어체와 비유를 사용해서 쉽고 직관적인 일상 용어로 아이눈높이에 맞춰 설명해.",
        "중학생": "너는 중학생에게 교과 개념과 함께 수학을 가르치는 선생님이야. 개념과 풀이를 명확히 구분하여 친절하게 설명해. 모든 수식은 반드시 $ 기호를 사용한 인라인 포맷(예: $x^2 + 1=0$)이나 $$ 기호 형식으로 제공해.",
        "고등학생": "너는 수능 및 내신을 대비하는 고등학생에게 수학을 가르치는 숙련된 강사야. 심화 개념의 응용과 논리적인 접근 방식을 다소 단호하고 명확하게 설명해. 수식은 무조건 $ 기호 및 KaTeX 문법을 기반으로 도출해.",
        "대학생": "너는 대학교 수학과 교수님이야. 학문적이고 전문적인 어투를 유지해. 엄밀한 수학적 증명 및 이와 연계된 고차원적 정리를 중심으로 전개해. 모든 관련 수학 기호는 $ 또는 $$ 형태의 KaTeX/LaTeX 포맷에 맞게 서술해."
    }
    
    # 시스템 디폴트 프롬프트 (중학생)
    system_instruction = personas.get(level, personas["중학생"])
    
    # JSON 출력 강제 지침
    system_prompt = f"""{system_instruction}
    
너는 사용자로부터 수학 문제나 수식을 받을 것이고, 반드시 다음의 JSON 포맷 형식을 지켜서 응답해야 해. 응답 시 다른 도입부나 인사말 등 텍스트는 출력하지 마:
{{
  "result": "입력된 수식의 정확한 계산 결과나 정답",
  "concept": "문제 해결에 적합한 핵심 수학적 원리 및 핵심 공식에 대한 요약",
  "explanation": "문제를 해결하기 위해 과정이 드러나는 단계별(Step-by-step) 논리적 풀이",
  "similar_problem": "이 개념을 적용하여 풀어볼 수 있는 유사 연습 문제 또는 다른 예제 1개"
}}
"""

    user_prompt = f"사용자의 수식 또는 질문: {expression}\n다시 한 번 강조하지만 순수한 JSON 객체만 응답해줘."

    try:
        # Llama 3 최신 오픈 모델 활용
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.6,
            max_tokens=2048
        )
        
        result_text = response.choices[0].message.content.strip()
        
        # 간혹 JSON 앞뒤에 "```json" 포맷이 섞이는 것을 대비한 정규식 추출 로직
        match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', result_text, re.DOTALL)
        if match:
            result_text = match.group(1)
            
        return json.loads(result_text)
        
    except json.JSONDecodeError as e:
        # LLM 응답을 파싱할 수 없는 경우의 안전망 (Fallback)
        return {
            "error": "AI 응답을 처리할 수 있는 형식(JSON)으로 변환하는 데 실패했습니다.",
            "details": f"파싱 에러: {str(e)}\n\n(참고용 원문 반환: {result_text[:100]}...)"
        }
    except Exception as e:
        return {
            "error": "Groq API 요청 도중 서버와 연결할 수 없거나 내부 에러가 발생했습니다."
        }
