"""
Project 4: Image or Text Recognition (Basic)

Before running this script, ensure you have the required dependencies installed:
    pip install opencv-python pytesseract numpy Pillow

For OCR (Path 1), you also need Google's Tesseract-OCR installed on your system.
Windows Download: https://github.com/UB-Mannheim/tesseract/wiki
"""

import os
import sys
import urllib.request
import argparse

try:
    import cv2
    import numpy as np
    import pytesseract
except ImportError as e:
    print(f"Error importing dependencies: {e}")
    print("Please install required packages using:")
    print("pip install opencv-python pytesseract numpy Pillow")
    sys.exit(1)

# Important: If you are on Windows, you must set the tesseract executable path.
# Replace this path with the path to your tesseract installation if necessary.
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def download_model_files():
    """Helper function to download MobileNet-SSD files if they are missing."""
    prototxt_url = "https://raw.githubusercontent.com/chuanqi305/MobileNet-SSD/master/deploy.prototxt"
    caffemodel_url = "https://github.com/chuanqi305/MobileNet-SSD/blob/master/mobilenet_iter_73000.caffemodel?raw=true"
    
    files = {
        "deploy.prototxt": prototxt_url,
        "mobilenet_iter_73000.caffemodel": caffemodel_url
    }
    
    for filename, url in files.items():
        if not os.path.exists(filename):
            print(f"Downloading {filename}...")
            urllib.request.urlretrieve(url, filename)
            print(f"Downloaded {filename} successfully.")
    
    return "deploy.prototxt", "mobilenet_iter_73000.caffemodel"

def perform_ocr(image_path):
    print(f"\n--- Path 1: Optical Character Recognition (OCR) ---")
    if not os.path.exists(image_path):
        print(f"Error: Image '{image_path}' not found.")
        return

    # Load image
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not read image.")
        return

    # Step 1: Grayscale conversion
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Step 2: Gaussian Blur (removes noise)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Step 3: Adaptive Thresholding (forcing binary decision)
    thresh = cv2.adaptiveThreshold(blur, 255, 
                                   cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                   cv2.THRESH_BINARY, 11, 2)

    # Tuning the PSM (Page Segmentation Mode) 
    custom_config = r'--oem 3 --psm 6'
    
    try:
        text = pytesseract.image_to_string(thresh, config=custom_config)
        print("\n--- Extracted Text ---")
        print(text)
        print("----------------------\n")
        
        # Display the processed images (Visual Confirmation)
        cv2.imshow("Original Image", image)
        cv2.imshow("Pre-Processed Image (Threshold)", thresh)
        print("Press any key in the image window to close...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    except Exception as e:
        print(f"OCR Failed: {e}")
        print("Make sure Tesseract-OCR is installed and the path is correctly set in the script (line 22).")


def perform_object_detection(image_path):
    print(f"\n--- Path 2: Object Detection with MobileNet-SSD ---")
    if not os.path.exists(image_path):
        print(f"Error: Image '{image_path}' not found.")
        return
        
    prototxt_path, model_path = download_model_files()

    # MobileNet SSD Classes
    CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
               "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
               "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
               "sofa", "train", "tvmonitor"]
    
    # Load the model
    print("Loading model...")
    net = cv2.dnn.readNetFromCaffe(prototxt_path, model_path)

    # Load image
    image = cv2.imread(image_path)
    (h, w) = image.shape[:2]

    # Step 1: Blob Construction
    # Resize to 300x300 network dimensions, perform mean subtraction
    blob = cv2.dnn.blobFromImage(cv2.resize(image, (300, 300)), 0.007843, 
                                 (300, 300), 127.5)

    # Pass blob through the network
    net.setInput(blob)
    detections = net.forward()

    # The 80% Threshold: The Confidence Filter
    confidence_threshold = 0.80

    for i in np.arange(0, detections.shape[2]):
        confidence = detections[0, 0, i, 2]

        if confidence > confidence_threshold:
            # Decoding the Matrix: Anatomy of a Bounding Box
            idx = int(detections[0, 0, i, 1])
            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            (startX, startY, endX, endY) = box.astype("int")

            label = f"{CLASSES[idx]}: {confidence * 100:.2f}%"
            print(f"Detected: {label}")

            # Draw bounding box and label
            cv2.rectangle(image, (startX, startY), (endX, endY), (0, 255, 0), 2)
            y = startY - 15 if startY - 15 > 15 else startY + 15
            cv2.putText(image, label, (startX, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Visual Confirmation
    cv2.imshow("Output", image)
    print("Press any key in the image window to close...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="DecodeLabs Project 4: Image or Text Recognition")
    parser.add_argument("--mode", type=str, choices=["ocr", "detect"], required=True, help="Execution Path: 'ocr' (Path 1) or 'detect' (Path 2)")
    parser.add_argument("--image", type=str, required=True, help="Path to input image")
    
    args = parser.parse_args()

    if args.mode == "ocr":
        perform_ocr(args.image)
    elif args.mode == "detect":
        perform_object_detection(args.image)
