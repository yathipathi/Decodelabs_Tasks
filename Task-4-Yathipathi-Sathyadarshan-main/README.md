# Project 4: Image or Text Recognition (Basic)

Welcome to the implementation of the DecodeLabs Project 4. This project demonstrates basic machine perception by providing two distinct execution paths:

- **Path 1: Optical Character Recognition (OCR)** - Extracts machine-readable strings from images using `pytesseract`.
- **Path 2: Object Detection** - Identifies and locates physical entities using `cv2.dnn` and MobileNet-SSD, applying an 80% confidence threshold filter.

All the code logic has been unified into a single file: `app.py`.

## Setup Instructions for VS Code (Windows)

### 1. Install Python Dependencies
Open a terminal in VS Code (`Terminal -> New Terminal`) and run:
```powershell
pip install opencv-python pytesseract numpy Pillow
```

### 2. Install Tesseract-OCR (For Path 1 ONLY)
If you wish to use the text recognition (OCR) feature, you need Google's Tesseract engine:
1. Download the Windows installer from: [UB-Mannheim Tesseract GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
2. Install it on your system (it installs to `C:\Program Files\Tesseract-OCR\` by default).

*(Note: Path 2 Object Detection works out-of-the-box without needing this step).*

## How to Run the Application

If typing `python` in your terminal opens the Microsoft Store, you should use the absolute path to your Python installation. The following commands use your specific Python path.

### Path 1: OCR
To extract text from an image (Make sure you have Tesseract installed!):
```powershell
& "C:\Users\YATHIPATHI SATHYA\AppData\Local\Python\pythoncore-3.14-64\python.exe" app.py --mode ocr --image test_text.jpg
```
*The application will display the original and pre-processed images. Press any key while focused on the image window to close it.*

### Path 2: Object Detection
To detect objects in an image (this will automatically download the required model files if they are missing):
```powershell
& "C:\Users\YATHIPATHI SATHYA\AppData\Local\Python\pythoncore-3.14-64\python.exe" app.py --mode detect --image test_object.jpg
```
*Only objects detected with greater than 80% confidence will have bounding boxes drawn around them.*

## Troubleshooting
- **"Python was not found" Error**: This happens when Windows maps `python` to the Windows Store. Always use the full `& "C:\..."` path as shown above, or turn off the app execution alias in your Windows settings.
