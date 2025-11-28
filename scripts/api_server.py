"""
Flask API server for IDS inference
Deploy this for production use
"""

from flask import Flask, request, jsonify
from src.ids_inference import load_inference_engine
import pandas as pd
from datetime import datetime
import logging

# Initialize Flask app
app = Flask(__name__)

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load inference engine (once at startup)
logger.info("Loading IDS inference engine...")
try:
    engine = load_inference_engine(
        model_path='best_ids_model.pth',
        artifacts_dir='.'
    )
    logger.info("✅ Inference engine loaded successfully")
except Exception as e:
    logger.error(f"❌ Failed to load inference engine: {e}")
    raise


# ============================================================
# API ENDPOINTS
# ============================================================

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'online',
        'service': 'IDS Inference API',
        'version': '1.0',
        'timestamp': datetime.now().isoformat()
    })


@app.route('/model/info', methods=['GET'])
def model_info():
    """Get model information"""
    try:
        info = engine.get_model_info()
        return jsonify({
            'status': 'success',
            'data': info
        })
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict single request
    
    Expected JSON:
    {
        "request_useragent": "Mozilla/5.0",
        "request_line_url": "/admin/login.php",
        "full_message_line": "SQL Injection detected",
        "request_line_method": "GET",
        "action": "block",
        "message_type": "warning",
        "response_status": 403
    }
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        # Validate required fields
        required_fields = [
            'request_useragent', 'request_line_url', 'full_message_line',
            'request_line_method', 'action', 'message_type', 'response_status'
        ]
        
        missing_fields = [f for f in required_fields if f not in data]
        if missing_fields:
            return jsonify({
                'status': 'error',
                'message': f'Missing required fields: {missing_fields}'
            }), 400
        
        # Make prediction
        result = engine.predict_single(**data)
        
        # Log prediction
        logger.info(f"Prediction: {result['prediction']} (confidence: {result['confidence']:.2%})")
        
        return jsonify({
            'status': 'success',
            'data': result,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/predict/batch', methods=['POST'])
def predict_batch():
    """
    Predict multiple requests
    
    Expected JSON:
    {
        "requests": [
            {
                "request_useragent": "...",
                "request_line_url": "...",
                ...
            },
            ...
        ]
    }
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        if 'requests' not in data or not isinstance(data['requests'], list):
            return jsonify({
                'status': 'error',
                'message': 'Expected "requests" as list'
            }), 400
        
        # Convert to DataFrame
        df = pd.DataFrame(data['requests'])
        
        # Make predictions
        results = engine.predict(df, return_proba=True)
        
        # Log
        logger.info(f"Batch prediction: {len(results)} requests processed")
        
        return jsonify({
            'status': 'success',
            'data': {
                'total': len(results),
                'predictions': results
            },
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Detailed analysis of request
    Returns prediction + feature importance
    """
    try:
        data = request.get_json()
        
        # Make prediction
        result = engine.predict_single(**data)
        
        # Add analysis
        analysis = {
            'prediction': result,
            'risk_level': 'HIGH' if result['confidence'] > 0.8 else 'MEDIUM' if result['confidence'] > 0.5 else 'LOW',
            'recommended_action': 'BLOCK' if result['prediction'] != 'Normal' else 'ALLOW',
            'analyzed_at': datetime.now().isoformat()
        }
        
        return jsonify({
            'status': 'success',
            'data': analysis
        })
    
    except Exception as e:
        logger.error(f"Analysis error: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


# ============================================================
# RUN SERVER
# ============================================================

if __name__ == '__main__':
    print("=" * 70)
    print("🚀 STARTING IDS INFERENCE API SERVER")
    print("=" * 70)
    print(f"\n📡 Server will run on: http://0.0.0.0:5000")
    print(f"\n📋 Available endpoints:")
    print(f"   GET  /                - Health check")
    print(f"   GET  /model/info      - Model information")
    print(f"   POST /predict         - Single prediction")
    print(f"   POST /predict/batch   - Batch prediction")
    print(f"   POST /analyze         - Detailed analysis")
    print(f"\n" + "=" * 70 + "\n")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=False  # Set to False in production
    )