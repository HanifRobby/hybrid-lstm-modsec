# IDS Model - Intrusion Detection System

## 📁 Project Structure

```
IDS_Project/
├── notebooks/          # Jupyter notebooks
├── models/            # Trained models & artifacts
├── src/               # Python modules
├── scripts/           # Executable scripts
├── data/              # Data files
└── logs/              # Log files
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Training (Notebook)
```bash
cd notebooks
jupyter notebook main.ipynb
# Run all cells
# Then run save_artifacts.ipynb
```

### 3. Inference (Notebook)
```bash
cd notebooks
jupyter notebook inference_demo.ipynb
```

### 4. Inference (Script)
```bash
python scripts/inference_example.py
```

### 5. API Server (Production)
```bash
python scripts/api_server.py
```

## 📝 Usage Examples

### Python Script
```python
from src.ids_inference import load_inference_engine

engine = load_inference_engine(
    model_path='models/best_ids_model.pth',
    artifacts_dir='models'
)

result = engine.predict_single(
    request_useragent='Mozilla/5.0',
    request_line_url='/admin/login.php',
    # ... other features
)

print(result['prediction'])
```

### Jupyter Notebook
```python
import sys
sys.path.append('../')  # Add project root

from src.ids_inference import load_inference_engine

engine = load_inference_engine(
    model_path='../models/best_ids_model.pth',
    artifacts_dir='../models'
)
```

## 📦 Required Files

After training, ensure these files exist in `models/`:
- `best_ids_model.pth`
- `vectorizers.pkl`
- `categorical_encoders.pkl`
- `label_encoder.pkl`
- `scaler.pkl`
- `model_config.json`
- `feature_info.json`