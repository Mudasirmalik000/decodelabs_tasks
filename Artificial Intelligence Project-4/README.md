<div align="center">
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/OpenCV-Computer_Vision-orange?style=for-the-badge&logo=opencv" />
  <img src="https://img.shields.io/badge/Tesseract-OCR-green?style=for-the-badge" />

  <h1>👁️ Project 4: Machine Perception Engine</h1>
  <p><strong>DecodeLabs Industrial Training Kit (Batch 2026)</strong><br/>Built by Mudasir Yaseen</p>
</div>

---

## 📖 Overview
Project 4 is the **Optional Mastery Phase** of the DecodeLabs AI Training Kit. It transitions engineering focus from structured data into **Machine Perception** — interpreting unstructured visual data. The project offers two execution paths delivered via a professional, minimalist web interface:
- **Path 1 (OCR):** Extracts text from images using Tesseract + OpenCV pre-processing.
- **Path 2 (Object Detection):** Detects physical objects using the MobileNet-SSD deep learning model.

Both paths gracefully fall back to validated demo simulations when dependencies are not installed.

## ✨ Features
- **Dual Execution Paths:** OCR and Object Detection switchable in the UI.
- **Live Pipeline Log:** Step-by-step processing log rendered after each run.
- **Confidence Threshold Gate:** Only detections above 80% confidence pass.
- **Demo Fallback Mode:** Works without Tesseract or MobileNet weights for evaluation.
- **Premium UI:** Spatial-Minimal design with Inter typography and gold accent.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+

### Setup Instructions

1. Navigate to the project folder.
2. **Install Dependencies:**
   ```bash
   pip install flask "opencv-python<=4.10.0.84" numpy pytesseract
   ```
   *(Note: OpenCV 5.0+ drops support for Caffe models, so version <=4.10 is required).*

3. **(Optional) For live OCR:** Install the Tesseract binary:
   - **Windows:** Download from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki), install it, and update the path in `app.py` if different from the default.
   - **macOS:** `brew install tesseract`
   - **Linux:** `sudo apt install tesseract-ocr`

4. **(Optional) For live Object Detection:** Download model weights and place in the project folder:
   - [MobileNetSSD_deploy.prototxt](https://raw.githubusercontent.com/nikmart/pi-object-detection/master/MobileNetSSD_deploy.prototxt.txt) (Save as `.prototxt`)
   - [MobileNetSSD_deploy.caffemodel](https://github.com/nikmart/pi-object-detection/raw/master/MobileNetSSD_deploy.caffemodel)

5. **Run the Server:**
   ```bash
   python app.py
   ```
6. **Access the App:** Open your browser at `http://127.0.0.1:5003`

---
*Created as part of the DecodeLabs Internship Program.*
