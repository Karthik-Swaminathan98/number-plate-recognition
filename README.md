# Number Plate Recognition

Detects and reads vehicle number plates from a live webcam feed using OpenCV contour detection and Tesseract OCR.

Built and tested on **Raspberry Pi 3 Model B+**.

## How It Works

1. Opens the webcam — press `q` to capture a frame and stop the feed
2. The captured frame is resized, converted to grayscale, and a bilateral filter is applied to reduce noise while preserving edges
3. Canny edge detection finds edges; contours are sorted by area to find the largest rectangular region (the number plate)
4. The plate region is masked, cropped, and passed to Tesseract OCR
5. The detected plate text is printed to the console and the cropped plate is saved as `NewPicture.jpg`

## Project Structure

```
.
├── numberplate.py   # Main script
├── 1.jpg            # Sample test image
├── 1.png            # Sample test image
├── 4.jpg            # Sample test image
├── 5.jpg            # Sample test image
└── README.md
```

## Requirements

- Python 3.7+
- Tesseract OCR installed on the system
- Raspberry Pi 3 Model B+ or any machine with a webcam

Install Python dependencies:

```bash
pip install opencv-python imutils numpy pytesseract pillow
```

Install Tesseract:

```bash
# Raspberry Pi / Debian
sudo apt install tesseract-ocr

# Windows — download installer from https://github.com/UB-Mannheim/tesseract/wiki
# Then update the path in numberplate.py:
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## Usage

```bash
python numberplate.py
```

- The webcam feed opens in a window
- Press `q` to capture a frame and run plate detection
- The detected plate text is printed in the terminal
- Cropped plate image saved as `NewPicture.jpg`

## Notes

- Works best with clear, well-lit number plates facing the camera directly
- Tesseract `--psm 11` mode is used (sparse text, find as much text as possible)
- The contour detection looks for the largest 4-sided polygon in the frame — position the plate to fill most of the frame for best results
