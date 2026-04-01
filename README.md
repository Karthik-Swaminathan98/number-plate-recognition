# Number Plate Recognition

Captures a frame from a webcam, finds the number plate using contour detection, and reads the text with Tesseract OCR. Tested on Raspberry Pi 3 Model B+.

Point the camera at a plate and press `q`. The script grays the frame, runs a bilateral filter to smooth noise while keeping edges, then uses Canny edge detection to find contours. It picks the largest 4-sided contour (the plate), masks and crops it, and passes that to Tesseract. The plate text prints to the terminal and the crop is saved as `NewPicture.jpg`.

## Setup

```bash
pip install opencv-python imutils numpy pytesseract pillow
```

Install Tesseract:

```bash
# Raspberry Pi / Debian
sudo apt install tesseract-ocr

# Windows — grab the installer from https://github.com/UB-Mannheim/tesseract/wiki
# then update this line in numberplate.py:
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## Run

```bash
python numberplate.py
```

Webcam opens, press `q` to capture. Works best when the plate is well-lit and roughly fills the frame. Tesseract runs in `--psm 11` mode (sparse text).
