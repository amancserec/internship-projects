# Face Mask Detection with Live Alert System

## Introduction
A real-time face mask detection system that uses computer vision and deep learning to detect whether people are wearing face masks through a webcam feed. When no mask is detected, the system displays a red alert with visual warning.

## Abstract
This project implements a Convolutional Neural Network (CNN) trained to classify faces as masked or unmasked. It integrates OpenCV's Haar Cascade classifier for face detection with a Keras-based CNN for mask classification. The system provides both CLI and Flask web interface for deployment flexibility.

## Tools Used
- Python 3.13
- TensorFlow 2.21 / Keras 3.14
- OpenCV 4.13
- NumPy, Matplotlib
- Flask

## Steps Involved in Building
1. Collected and preprocessed face mask dataset (Kaggle)
2. Built CNN with 4 conv blocks + dropout regularization
3. Trained model with early stopping and LR reduction
4. Integrated Haar Cascades for real-time face detection
5. Added alert system with color-coded bounding boxes
6. Built Flask web interface for remote monitoring
7. Tested with live webcam feed

## Conclusion
Achieved real-time mask detection with alerting capabilities. The system demonstrates practical CNN deployment for public health monitoring.

## How to Run
```bash
pip install -r requirements.txt
python train.py              # Train the model
python mask_detector.py      # Run webcam detection
python app.py                # Start web web interface
```

## Project Structure
```
face-mask-detection/
├── train.py              # Model training script
├── mask_detector.py      # Main detection script
├── app.py                # Flask web interface
├── requirements.txt      # Dependencies
└── README.md            # This file
```
