"""
Face Mask Detection - Flask Web Application
=============================================
Provides a web interface for real-time mask detection via webcam stream.
Also supports uploading images for mask classification.

Routes:
    /           - Home page with webcam feed
    /video_feed - Video streaming route
    /upload     - Image upload and classify
"""

import os
import cv2
import numpy as np
import threading
import time
from flask import Flask, render_template, Response, request, jsonify, redirect, url_for
from tensorflow import keras

# ============================================================
# Configuration
# ============================================================
IMG_SIZE = 128
MODEL_PATH = "mask_detector_model.h5"
FACE_CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
UPLOAD_FOLDER = "static/uploads"

# Create Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ============================================================
# Global variables
# ============================================================
model = None
face_cascade = None
camera = None
lock = threading.Lock()

# Shared frame for streaming
output_frame = None
detection_results = []


def load_model():
    """Load the trained CNN model and face cascade."""
    global model, face_cascade
    
    if not os.path.exists(MODEL_PATH):
        print("[WARNING] Model not found. Training with synthetic data...")
        import train_model
        train_model.main()
    
    print("[INFO] Loading model...")
    model = keras.models.load_model(MODEL_PATH)
    face_cascade = cv2.CascadeClassifier(FACE_CASCADE_PATH)
    print("[INFO] Model and cascade loaded successfully.")


def classify_face(face_img):
    """
    Classify a face image as mask or no-mask.
    Returns (label, confidence, color_bgr)
    """
    face_resized = cv2.resize(face_img, (IMG_SIZE, IMG_SIZE))
    face_normalized = face_resized.astype("float32") / 255.0
    face_input = np.expand_dims(face_normalized, axis=0)
    
    prediction = model.predict(face_input, verbose=0)[0][0]
    
    if prediction > 0.5:
        return "With Mask", float(prediction), (0, 255, 0)
    else:
        return "Without Mask", float(1 - prediction), (0, 0, 255)


def detect_and_classify(frame):
    """
    Detect faces in frame and classify each for mask/no-mask.
    Returns annotated frame and list of detection results.
    """
    global face_cascade
    
    results = []
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
    )
    
    for (x, y, w, h) in faces:
        pad = 10
        y1, y2 = max(0, y - pad), min(frame.shape[0], y + h + pad)
        x1, x2 = max(0, x - pad), min(frame.shape[1], x + w + pad)
        
        face_crop = frame[y1:y2, x1:x2]
        if face_crop.size == 0:
            continue
        
        label, confidence, color = classify_face(face_crop)
        
        # Draw bounding box
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 3)
        
        # Draw label
        text = f"{label} ({confidence*100:.1f}%)"
        (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
        cv2.rectangle(frame, (x, y - th - 15), (x + tw + 10, y), color, -1)
        cv2.putText(frame, text, (x + 5, y - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # No-mask alert border
        if label == "Without Mask":
            cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), (0, 0, 255), 8)
            alert = "NO MASK DETECTED!"
            (aw, ah), _ = cv2.getTextSize(alert, cv2.FONT_HERSHEY_SIMPLEX, 1.0, 3)
            cv2.putText(frame, alert, (frame.shape[1] // 2 - aw // 2, 45),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)
        
        results.append({
            "label": label,
            "confidence": round(confidence * 100, 1),
            "position": {"x": int(x), "y": int(y), "w": int(w), "h": int(h)}
        })
    
    return frame, results


def camera_thread():
    """
    Background thread that continuously captures frames from webcam,
    runs face detection + mask classification, and updates the output frame.
    """
    global output_frame, detection_results, camera
    
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        print("[ERROR] Cannot open webcam!")
        return
    
    # Lower resolution for smoother streaming
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    while True:
        ret, frame = camera.read()
        if not ret:
            time.sleep(0.1)
            continue
        
        frame = cv2.flip(frame, 1)  # Mirror effect
        annotated_frame, results = detect_and_classify(frame)
        
        with lock:
            output_frame = annotated_frame.copy()
            detection_results = results
    
    camera.release()


def generate_frames():
    """
    Generator function for video streaming.
    Yields JPEG-encoded frames for the HTML video element.
    """
    global output_frame
    
    while True:
        with lock:
            if output_frame is None:
                time.sleep(0.1)
                continue
            frame = output_frame.copy()
        
        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')


# ============================================================
# Flask Routes
# ============================================================

@app.route('/')
def index():
    """Home page with webcam feed and detection info."""
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    """Video streaming route for the webcam feed."""
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/detection_status')
def detection_status():
    """API endpoint returning current detection results as JSON."""
    with lock:
        results = detection_results.copy()
    return jsonify({"detections": results, "count": len(results)})


@app.route('/upload', methods=['POST'])
def upload():
    """Handle image upload and classify for mask detection."""
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    # Save uploaded file
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)
    
    # Read and process the image
    img = cv2.imread(filepath)
    if img is None:
        return jsonify({"error": "Cannot read image"}), 400
    
    annotated, results = detect_and_classify(img)
    
    # Save annotated image
    result_path = os.path.join(app.config['UPLOAD_FOLDER'], "result_" + file.filename)
    cv2.imwrite(result_path, annotated)
    
    return jsonify({
        "results": results,
        "result_image": "/static/uploads/result_" + file.filename,
        "original_image": "/static/uploads/" + file.filename
    })


# ============================================================
# Main Entry Point
# ============================================================

if __name__ == '__main__':
    print("=" * 60)
    print("  Face Mask Detection - Flask Web Application")
    print("=" * 60)
    
    # Load model
    load_model()
    
    # Start camera thread
    print("[INFO] Starting camera thread...")
    cam_thread = threading.Thread(target=camera_thread, daemon=True)
    cam_thread.start()
    time.sleep(2)  # Wait for camera to initialize
    
    # Run Flask app
    print("[INFO] Starting Flask server at http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
