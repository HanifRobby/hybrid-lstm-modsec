"""
Test client for IDS API
"""

import requests
import json

API_URL = "http://localhost:5000"

print("=" * 70)
print("🧪 TESTING IDS INFERENCE API")
print("=" * 70)

# Test 1: Health check
print("\n1️⃣ Testing health check...")
response = requests.get(f"{API_URL}/")
print(f"   Status: {response.status_code}")
print(f"   Response: {response.json()}")

# Test 2: Model info
print("\n2️⃣ Getting model info...")
response = requests.get(f"{API_URL}/model/info")
print(f"   Status: {response.status_code}")
info = response.json()
print(f"   Classes: {info['data']['classes']}")

# Test 3: Single prediction
print("\n3️⃣ Testing single prediction...")
test_request = {
    "request_useragent": "Mozilla/5.0",
    "request_line_url": "/admin/login.php?id=1 OR 1=1",
    "full_message_line": "SQL Injection Attempt",
    "request_line_method": "GET",
    "action": "block",
    "message_type": "warning",
    "response_status": 403
}

response = requests.post(
    f"{API_URL}/predict",
    json=test_request,
    headers={'Content-Type': 'application/json'}
)
print(f"   Status: {response.status_code}")
result = response.json()
print(f"   Prediction: {result['data']['prediction']}")
print(f"   Confidence: {result['data']['confidence']:.2%}")

# Test 4: Batch prediction
print("\n4️⃣ Testing batch prediction...")
batch_requests = {
    "requests": [
        test_request,
        {
            "request_useragent": "curl/7.68.0",
            "request_line_url": "/upload?file=../../../etc/passwd",
            "full_message_line": "Path traversal detected",
            "request_line_method": "POST",
            "action": "block",
            "message_type": "error",
            "response_status": 403
        }
    ]
}

response = requests.post(
    f"{API_URL}/predict/batch",
    json=batch_requests,
    headers={'Content-Type': 'application/json'}
)
print(f"   Status: {response.status_code}")
result = response.json()
print(f"   Total predictions: {result['data']['total']}")
for i, pred in enumerate(result['data']['predictions'], 1):
    print(f"      Request {i}: {pred['prediction']} ({pred['confidence']:.2%})")

print("\n" + "=" * 70)
print("✅ ALL API TESTS COMPLETED")
print("=" * 70)