# 🎭 Facial Emotion Recognition API

ระบบจำแนกอารมณ์จากใบหน้าด้วย Deep Learning (CNN)

## 📋 รายละเอียด

โมเดลนี้สามารถจำแนกอารมณ์จากใบหน้าได้ 7 ประเภท:
- 😠 โกรธ (Angry)
- 🤢 รังเกียจ (Disgust)
- 😨 กลัว (Fear)
- 😊 มีความสุข (Happy)
- 😐 เฉยๆ (Neutral)
- 😢 เศร้า (Sad)
- 😲 ประหลาดใจ (Surprise)

## 🚀 วิธีใช้งาน

### 1. รันบน Localhost

#### Mac/Linux:
```bash
chmod +x run_local.sh
./run_local.sh
```

#### Windows:
```bash
run_local.bat
```

#### หรือรันโดยตรง:
```bash
pip install -r requirements.txt
python flask_app.py
```

API จะทำงานที่: `http://localhost:5000`

### 2. รันด้วย Docker

```bash
# Build image
docker build -t emotion-api .

# Run container
docker run -p 5000:5000 emotion-api
```

### 3. Deploy บน Cloud

#### Railway.app (แนะนำ):
1. สร้าง account ที่ https://railway.app
2. เชื่อม GitHub repository
3. Deploy อัตโนมัติ

#### Heroku:
```bash
heroku create your-app-name
git push heroku main
```

#### Google Cloud Run:
```bash
gcloud builds submit --config cloudbuild.yaml
```

## 📡 API Endpoints

### GET /
ข้อมูลพื้นฐานของ API

### GET /health
```json
{
  "status": "ok",
  "model": "loaded"
}
```

### GET /emotions
```json
{
  "emotions": [
    {"id": 0, "name": "angry", "name_th": "โกรธ"},
    ...
  ]
}
```

### POST /predict
**Request:**
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

**Response:**
```json
{
  "success": true,
  "faces_count": 1,
  "results": [
    {
      "emotion": "happy",
      "emotion_th": "มีความสุข",
      "confidence": 0.95,
      "probabilities": {
        "angry": 0.01,
        "disgust": 0.00,
        "fear": 0.01,
        "happy": 0.95,
        "neutral": 0.02,
        "sad": 0.00,
        "surprise": 0.01
      },
      "bbox": {
        "x": 100,
        "y": 120,
        "w": 150,
        "h": 150
      }
    }
  ]
}
```

## 🧪 ทดสอบ API

### ใช้ cURL:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"image": "base64_encoded_image"}'
```

### ใช้ Python:
```python
import requests
import base64

# อ่านรูปและแปลงเป็น base64
with open('image.jpg', 'rb') as f:
    image_b64 = base64.b64encode(f.read()).decode()

# ส่ง request
response = requests.post(
    'http://localhost:5000/predict',
    json={'image': image_b64}
)

print(response.json())
```

### ใช้ JavaScript:
```javascript
const response = await fetch('http://localhost:5000/predict', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    image: base64Image
  })
});

const result = await response.json();
console.log(result);
```

## 📦 ไฟล์ที่จำเป็น

- `emotion_recognition_model.keras` - โมเดล TensorFlow
- `flask_app.py` - Flask API
- `requirements.txt` - Python dependencies
- `Dockerfile` - Docker configuration

## 🔧 Technology Stack

- **Framework**: TensorFlow/Keras
- **API**: Flask
- **Computer Vision**: OpenCV
- **Dataset**: FER-2013
- **Model**: CNN (Convolutional Neural Network)

## 📊 Model Performance

- Test Accuracy: ~65-70%
- Dataset: FER-2013 (28,709 images)
- Input Size: 48x48 grayscale
- Architecture: 3 Conv Blocks + 2 Dense Layers

## 🤝 การใช้งาน

API นี้สามารถนำไปใช้ใน:
- ✓ Mobile Applications
- ✓ Web Applications  
- ✓ Security Systems
- ✓ Customer Service Analytics
- ✓ Healthcare Applications
- ✓ Education Technology

## 📝 License

MIT License

## 👨‍💻 Author

Created with ❤️ using Google Colab

## 🙏 Acknowledgments

- Dataset: FER-2013 from Kaggle
- Framework: TensorFlow & Keras
- Deployment: Flask
