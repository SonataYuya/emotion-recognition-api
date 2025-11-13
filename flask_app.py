from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import cv2
import numpy as np
import base64

app = Flask(__name__)
CORS(app)

# โหลดโมเดล
model = tf.keras.models.load_model('emotion_recognition_model.keras')
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

emotion_labels = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
emotion_labels_th = ['โกรธ', 'รังเกียจ', 'กลัว', 'มีความสุข', 'เฉยๆ', 'เศร้า', 'ประหลาดใจ']

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'Facial Emotion Recognition API',
        'version': '1.0.0',
        'endpoints': {
            'POST /predict': 'ทำนายอารมณ์จากรูป (base64)',
            'GET /emotions': 'ดูรายการอารมณ์ทั้งหมด',
            'GET /health': 'เช็คสถานะ API'
        }
    })

@app.route('/emotions', methods=['GET'])
def get_emotions():
    return jsonify({
        'emotions': [
            {'id': i, 'name': en, 'name_th': th}
            for i, (en, th) in enumerate(zip(emotion_labels, emotion_labels_th))
        ]
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'model': 'loaded'})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        image_data = data['image'].split(',')[1] if ',' in data['image'] else data['image']
        
        # Decode base64
        image_bytes = base64.b64decode(image_data)
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # แปลงเป็น grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # ตรวจจับใบหน้า
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        if len(faces) == 0:
            return jsonify({'error': 'ไม่พบใบหน้าในรูป'}), 400
        
        results = []
        for (x, y, w, h) in faces:
            face = gray[y:y+h, x:x+w]
            face_resized = cv2.resize(face, (48, 48))
            face_normalized = face_resized / 255.0
            face_input = face_normalized.reshape(1, 48, 48, 1)
            
            prediction = model.predict(face_input, verbose=0)
            emotion_idx = int(np.argmax(prediction))
            confidence = float(prediction[0][emotion_idx])
            
            results.append({
                'emotion': emotion_labels[emotion_idx],
                'emotion_th': emotion_labels_th[emotion_idx],
                'confidence': confidence,
                'probabilities': {
                    emotion_labels[i]: float(prediction[0][i]) 
                    for i in range(7)
                },
                'bbox': {'x': int(x), 'y': int(y), 'w': int(w), 'h': int(h)}
            })
        
        return jsonify({
            'success': True,
            'faces_count': len(faces),
            'results': results
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
