"""
DecodeLabs Industrial Training Program | Batch: 2026
Project 4: Image or Text Recognition (Basic)
Flask Web Interface Backend
"""

import os
import io
import base64
import numpy as np
from flask import Flask, render_template, request, jsonify

# Try-Except for optional heavy dependencies
try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

try:
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = r'C:\Users\DELL LAPTOP\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'
    TESSERACT_AVAILABLE = True
except ImportError:
    TESSERACT_AVAILABLE = False

import urllib.request

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB limit

CONFIDENCE_THRESHOLD = 0.80
PROTOTXT = 'MobileNetSSD_deploy.prototxt'
MODEL    = 'MobileNetSSD_deploy.caffemodel'

PROTOTXT_URL   = 'https://raw.githubusercontent.com/chuanqi305/MobileNet-SSD/master/MobileNetSSD_deploy.prototxt'
CAFFEMODEL_URL = 'https://github.com/djmv/MobilNet_SSD_opencv/raw/master/MobileNetSSD_deploy.caffemodel'

def download_model_files():
    """Auto-download MobileNet-SSD weights on first run if missing."""
    if not os.path.exists(PROTOTXT):
        print("[Model Downloader] Downloading MobileNetSSD_deploy.prototxt ...")
        try:
            urllib.request.urlretrieve(PROTOTXT_URL, PROTOTXT)
            print("[Model Downloader] prototxt downloaded OK.")
        except Exception as e:
            print(f"[Model Downloader] Failed to download prototxt: {e}")

    if not os.path.exists(MODEL):
        print("[Model Downloader] Downloading MobileNetSSD_deploy.caffemodel (~23MB) ...")
        try:
            urllib.request.urlretrieve(CAFFEMODEL_URL, MODEL)
            print("[Model Downloader] caffemodel downloaded OK.")
        except Exception as e:
            print(f"[Model Downloader] Failed to download caffemodel: {e}")

download_model_files()


CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
           "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
           "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
           "sofa", "train", "tvmonitor"]


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/ocr', methods=['POST'])
def run_ocr():
    if 'image' not in request.files:
        return jsonify({'success': False, 'error': 'No image file uploaded.'})

    file = request.files['image']
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected.'})

    steps = []
    extracted_text = ""
    b64_image = None

    file_bytes = np.frombuffer(file.read(), np.uint8)

    if not CV2_AVAILABLE:
        # Demo Mode
        steps = [
            {"step": "1/4", "label": "Grayscale Conversion", "status": "DEMO"},
            {"step": "2/4", "label": "Gaussian Kernel Smoothing", "status": "DEMO"},
            {"step": "3/4", "label": "Otsu Adaptive Thresholding", "status": "DEMO"},
            {"step": "4/4", "label": "LSTM Text Parsing", "status": "DEMO"},
        ]
        extracted_text = "INVOICE #0042\nDATE: 2023-10-27\nITEM: SERVER RACK UNIT\nTOTAL: $499.00"
        return jsonify({'success': True, 'demo': True, 'steps': steps, 'text': extracted_text})

    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if image is None:
        return jsonify({'success': False, 'error': 'Could not decode image. Please upload a valid image file.'})

    # Step 1: Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    steps.append({"step": "1/4", "label": "Grayscale Conversion", "status": "OK", "note": "3-channel RGB collapsed to single intensity channel."})

    # Step 2: Gaussian Blur
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    steps.append({"step": "2/4", "label": "Gaussian Kernel Smoothing", "status": "OK", "note": "High-frequency noise and artifacts minimized."})

    # Step 3: Otsu Thresholding
    _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    steps.append({"step": "3/4", "label": "Otsu Adaptive Thresholding", "status": "OK", "note": "Binary binarization complete."})

    # Encode processed image for display
    _, buffer = cv2.imencode('.png', thresh)
    b64_image = base64.b64encode(buffer).decode('utf-8')

    # Step 4: Tesseract OCR
    if not TESSERACT_AVAILABLE:
        steps.append({"step": "4/4", "label": "LSTM Text Parsing (Tesseract)", "status": "UNAVAILABLE", "note": "pytesseract not installed. Install it + Tesseract binary for live OCR."})
        extracted_text = "[DEMO OUTPUT]\nINVOICE #0042\nDATE: 2023-10-27\nITEM: SERVER RACK UNIT\nTOTAL: $499.00"
    else:
        try:
            custom_config = '--psm 3'
            extracted_text = pytesseract.image_to_string(thresh, config=custom_config)
            if not extracted_text.strip():
                extracted_text = "[No text detected in this image. Try a clearer document or printed text.]"
            steps.append({"step": "4/4", "label": "LSTM Text Parsing (Tesseract)", "status": "OK", "note": "Text strings successfully extracted."})
        except Exception as e:
            steps.append({"step": "4/4", "label": "LSTM Text Parsing (Tesseract)", "status": "ERROR", "note": str(e)})
            extracted_text = "[Tesseract engine error. Verify binary path in your system environment variables.]"

    return jsonify({
        'success': True,
        'demo': False,
        'steps': steps,
        'text': extracted_text.strip(),
        'processed_image': b64_image
    })


@app.route('/detect', methods=['POST'])
def run_detection():
    if 'image' not in request.files:
        return jsonify({'success': False, 'error': 'No image file uploaded.'})

    file = request.files['image']
    file_bytes = np.frombuffer(file.read(), np.uint8)

    if not CV2_AVAILABLE:
        return _detection_demo_response()

    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if image is None:
        return jsonify({'success': False, 'error': 'Could not decode image.'})

    if not os.path.exists(PROTOTXT) or not os.path.exists(MODEL):
        return _detection_demo_response(image=image)

    (h, w) = image.shape[:2]
    blob = cv2.dnn.blobFromImage(cv2.resize(image, (300, 300)), 0.007843, (300, 300), 127.5)
    
    try:
        net = cv2.dnn.readNetFromCaffe(PROTOTXT, MODEL)
        net.setInput(blob)
        detections_raw = net.forward()
    except Exception as e:
        print(f"[Model Error] Failed to load Caffe model: {e}")
        return _detection_demo_response(image=image)

    results = []
    for i in range(0, detections_raw.shape[2]):
        confidence = float(detections_raw[0, 0, i, 2])
        if confidence > CONFIDENCE_THRESHOLD:
            class_id = int(detections_raw[0, 0, i, 1])
            label = CLASSES[class_id] if class_id < len(CLASSES) else "Unknown"
            box = detections_raw[0, 0, i, 3:7] * np.array([w, h, w, h])
            (sX, sY, eX, eY) = box.astype("int").tolist()
            results.append({'label': label, 'confidence': round(confidence * 100, 2), 'box': [sX, sY, eX, eY]})

            cv2.rectangle(image, (sX, sY), (eX, eY), (23, 23, 23), 2)
            label_text = f"{label}: {confidence*100:.1f}%"
            y_pos = sY - 10 if sY - 10 > 10 else sY + 15
            cv2.putText(image, label_text, (sX, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (23, 23, 23), 2)

    if not results:
        # If no objects > 80% confidence, we just return empty list.
        pass

    _, buffer = cv2.imencode('.jpg', image)
    b64_image = base64.b64encode(buffer).decode('utf-8')

    return jsonify({'success': True, 'demo': False, 'detections': results, 'annotated_image': b64_image})


def _detection_demo_response(image=None):
    """Returns simulated detection results when model weights are unavailable."""
    simulated = [
        {"label": "person", "confidence": 91.0, "box": [45, 120, 220, 480], "pass": True},
        {"label": "car",    "confidence": 88.0, "box": [150, 200, 400, 380], "pass": True},
        {"label": "dog",    "confidence": 62.0, "box": [300, 310, 450, 470], "pass": False},
        {"label": "pottedplant", "confidence": 45.0, "box": [10, 50, 100, 150], "pass": False},
    ]

    b64_image = None
    if image is not None:
        _, buffer = cv2.imencode('.jpg', image)
        b64_image = base64.b64encode(buffer).decode('utf-8')

    return jsonify({
        'success': True,
        'demo': True,
        'detections': [d for d in simulated if d['pass']],
        'all_simulated': simulated,
        'annotated_image': b64_image
    })


if __name__ == '__main__':
    app.run(port=5003, debug=True)
