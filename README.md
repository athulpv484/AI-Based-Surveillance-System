# AI-Based Surveillance System

## Overview

AI-Based Surveillance System is a real-time intelligent monitoring application developed using Python, OpenCV, Flask, and YOLOv8. The system captures live video from a webcam, performs object detection using a Deep Learning model, analyzes activities, generates alerts, stores evidence screenshots, maintains event logs, and provides a web-based monitoring interface.

This project demonstrates the practical use of Artificial Intelligence and Computer Vision in surveillance and security applications.

---

## Objectives

* Monitor live video streams in real time.
* Detect objects using a Deep Learning model.
* Analyze activities for surveillance purposes.
* Generate alerts when suspicious activities are detected.
* Save screenshots as evidence.
* Maintain surveillance logs.
* Provide a web-based monitoring dashboard.

---

## Technologies Used

### Programming Language

* Python 3

### Libraries and Frameworks

* OpenCV
* Flask
* Ultralytics YOLOv8
* PyTorch
* NumPy

### AI Model

* YOLOv8n (Nano Version)

### Development Tools

* Visual Studio Code
* Python Virtual Environment (venv)

---

## System Workflow

```text
Webcam
   │
   ▼
Frame Capture (OpenCV)
   │
   ▼
Object Detection (YOLOv8n)
   │
   ▼
Activity Analysis
   │
   ▼
Suspicious Event Detection
   │
   ▼
Alert Generation
   │
   ├── Screenshot Storage
   │
   └── Event Logging
   │
   ▼
Flask Dashboard
```

---

## Key Features

* Real-Time Webcam Monitoring
* YOLOv8 Object Detection
* Suspicious Activity Analysis
* Automatic Alert Generation
* Screenshot Evidence Storage
* Event Logging System
* Object Tracking
* Flask-Based Monitoring Dashboard
* Login Authentication Interface

---

## Project Structure

```text
AI_SURVEILLANCE_PROJECT/
│
├── app/
│   ├── static/
│   │   └── style.css
│   │
│   ├── templates/
│   │   ├── dashboard.html
│   │   └── login.html
│   │
│   ├── alert_manager.py
│   ├── camera.py
│   ├── detect.py
│   ├── main.py
│   ├── suspicious.py
│   ├── tracker.py
│   ├── webapp.py
│   └── yolov8n.pt
│
├── logs/
│   └── alerts.log
│
├── models/
│   └── yolov8n.pt
│
├── screenshots/
│   └── alert_*.jpg
│
├── requirements.txt
├── README.md
│
└── venv/
```

---

## Module Description

### camera.py

Captures frames from the webcam and provides live video input to the system.

### detect.py

Loads the YOLOv8 model and performs object detection on video frames.

### suspicious.py

Analyzes detected objects and activities to identify suspicious events.

### tracker.py

Tracks detected objects across consecutive frames.

### alert_manager.py

Handles alert generation, screenshot storage, and log recording.

### webapp.py

Implements the Flask web application and dashboard functionality.

### main.py

Main execution file that integrates all system modules.

### dashboard.html

Displays surveillance information through a web interface.

### login.html

Provides a login page for user access.

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Based-Surveillance-System.git
```

### Move to the Project Directory

```bash
cd AI-Based-Surveillance-System
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

Navigate to the application directory:

```bash
cd app
```

Run the surveillance system:

```bash
python main.py
```

Or run the Flask application:

```bash
python webapp.py
```

---

## System Output

The system performs the following tasks:

* Captures live webcam video
* Detects objects using YOLOv8
* Tracks detected objects
* Analyzes activities
* Generates alerts
* Saves evidence screenshots
* Maintains event logs
* Displays monitoring information through the dashboard

---

## Applications

* Home Security Monitoring
* Office Surveillance
* Educational AI Projects
* Smart Monitoring Systems
* Computer Vision Demonstrations
* Research and Development

---

## Future Enhancements

* CCTV Camera Integration
* RTSP Stream Support
* Face Recognition
* Email Notifications
* Mobile Alerts
* Cloud Storage Integration
* Multi-Camera Surveillance

---

## Conclusion

The AI-Based Surveillance System demonstrates the integration of Artificial Intelligence, Deep Learning, and Computer Vision for real-time monitoring applications. By combining webcam-based video capture, YOLOv8 object detection, activity analysis, alert generation, screenshot storage, event logging, and a Flask-based dashboard, the system provides a foundation for intelligent surveillance and security solutions.
