import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from ai_service import generate_learning_content
from dotenv import load_dotenv

# 로컬 환경 변수 로드 (.env 파일이 존재할 경우)
load_dotenv()

app = Flask(__name__)

# 프론트엔드와 독립적으로 운영될 때(Local 또는 Vercel 분리 배포 시) 발생할 수 있는 CORS 문제 해결
CORS(app)

# 서버 로깅 설정 (백엔드 오류 추적을 위함)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@app.route('/api/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        expression = data.get('expression', '')
        level = data.get('level', '중학생')

        # 예외 처리: 데이터 누락 검증
        if not expression:
            logger.warning("요청 실패: 수식 파라미터가 비어 있습니다.")
            return jsonify({"error": "수식이나 질문이 입력되지 않았습니다."}), 400

        logger.info(f"AI 연산 요청 수신 - 학력: [{level}], 입력: [{expression}]")

        # Groq API 서비스 호출을 통한 맞춤형 콘텐츠 생성
        result = generate_learning_content(expression, level)
        
        # ai_service 자체 에러 처리 반환
        if "error" in result:
            logger.error(f"AI 처리 중 오류: {result.get('error')} | 상세: {result.get('details', '')}")
            return jsonify(result), 500
            
        logger.info("AI 연산 처리가 성공적으로 완료되었습니다.")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"서버 내부 알 수 없는 오류: {str(e)}", exc_info=True)
        return jsonify({"error": "서버 내부에서 처리 중 문제가 발생했습니다."}), 500

# Vercel Serverless Function 배포 규격을 위한 handler
if __name__ == '__main__':
    # 로컬 테스트용 실행: debug 모드를 통해 실시간 소스코드 반영 지원
    app.run(debug=True, port=5000)
