"""
Standalone inference example script
"""

import sys
from pathlib import Path

# Add src to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from src.ids_inference import load_inference_engine
import pandas as pd

def main():
    print("=" * 70)
    print("🔍 IDS MODEL INFERENCE - STANDALONE EXAMPLE")
    print("=" * 70)
    
    # Load engine
    engine = load_inference_engine(
        model_path=project_root / 'models' / 'best_ids_model.pth',
        artifacts_dir=project_root / 'models'
    )
    
    # Show model info
    info = engine.get_model_info()
    print(f"\n📊 Model Info:")
    print(f"   Classes: {info['classes']}")
    print(f"   Device: {info['device']}")
    
    # Single prediction
    print("\n\n📌 Single Request Prediction")
    print("-" * 70)
    
    result = engine.predict_single(
        request_useragent='Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
        request_line_url='/admin/login.php?id=1 OR 1=1',
        full_message_line='SQL Injection Attempt Detected',
        request_line_method='GET',
        action='block',
        message_type='warning',
        response_status=403
    )
    
    print(f"\n🎯 Prediction Result:")
    print(f"   Attack Type: {result['prediction']}")
    print(f"   Confidence: {result['confidence']:.2%}")
    
    # Batch prediction
    print("\n\n📌 Batch Prediction")
    print("-" * 70)
    
    requests = {
        'request_useragent': ['Mozilla/5.0', 'curl/7.68.0'],
        'request_line_url': [
            '/admin/login.php?id=1 OR 1=1',
            '/upload.php?file=../../../etc/passwd'
        ],
        'full_message_line': ['SQL Injection detected', 'Path Traversal attempt'],
        'request_line_method': ['GET', 'POST'],
        'action': ['block', 'block'],
        'message_type': ['warning', 'error'],
        'response_status': [403, 403]
    }
    
    df = pd.DataFrame(requests)
    predictions = engine.predict(df, return_proba=True)
    
    for i, pred in enumerate(predictions):
        print(f"\n   Request {i+1}:")
        print(f"      URL: {requests['request_line_url'][i][:50]}")
        print(f"      Predicted: {pred['prediction']}")
        print(f"      Confidence: {pred['confidence']:.2%}")
    
    print("\n" + "=" * 70)
    print("✅ INFERENCE DEMO COMPLETED")
    print("=" * 70)

if __name__ == '__main__':
    main()