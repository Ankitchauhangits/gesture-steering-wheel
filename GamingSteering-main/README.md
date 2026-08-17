# 🎮 Gesture-Controlled Virtual Steering Wheel

<p align="center">
  <b>Turn your webcam into a hands-free virtual racing wheel.</b><br>
  Real-time hand tracking • Gesture control • Virtual Xbox 360 controller • OpenCV • MediaPipe
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-red?logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange" alt="MediaPipe">
  <img src="https://img.shields.io/badge/vgamepad-Virtual%20Xbox-green" alt="vgamepad">
  <img src="https://img.shields.io/badge/Platform-Windows-lightgrey" alt="Windows">
</p>

---

## 📌 Overview

This project turns real-time hand movements captured through a webcam into **virtual Xbox controller inputs**. It tracks both hands using **MediaPipe Hands**, calculates the angle between them to derive steering input, and sends the result to a **virtual Xbox 360 controller** via `vgamepad`.

| Gesture | Controller Input | Action |
|---|---|---|
| 🤜 Both hands closed | RT | Accelerate |
| 🖐️ Both hands open | LT | Brake |
| 🤜 + 🖐️ Mixed | RT/LT released | Neutral |
| ↙️ Hands tilted left | Left Stick X < 0 | Steer Left |
| ↘️ Hands tilted right | Left Stick X > 0 | Steer Right |
| 👐 Hands lost | All inputs released | Safety Neutral |

---

## ✨ Key Features

- Real-time two-hand tracking with MediaPipe
- Wrist-to-wrist steering angle calculation with dead-zone & smoothing
- Virtual Xbox 360 controller support (analog steering, RT/LT accel-brake)
- Automatic controller reset on lost tracking
- Live dashboard: FPS, speedometer, animated steering wheel, accel/brake levels

---

## 🏗️ How It Works

```text
Webcam → OpenCV → MediaPipe Hand Tracking
                        │
        ┌───────────────┴───────────────┐
        ▼                               ▼
  Wrist Positions                 Finger Gestures
        │                               │
 Steering Angle                  Accel / Brake
 (dead-zone + smoothing)          Classification
        │                               │
        └───────────────┬───────────────┘
                         ▼
              vgamepad / Virtual Xbox Controller
                         ▼
                  Racing / Game App
```

**Steering:** angle = `atan2(dy, dx)` between wrists → mapped to Left Stick X, with a 12° dead-zone, 6° release-zone, and 3-frame smoothing to reduce jitter.

**Throttle:** counts extended fingers per hand (threshold: 3) to classify each hand as open/closed → both closed = accelerate (RT), both open = brake (LT), mixed = neutral.

**Safety:** if tracking is lost for 8 frames, all inputs reset to neutral so the game doesn't get stuck mid-input.

---

## ⚙️ Requirements

**Hardware:** Windows PC, webcam, keyboard, a game that supports Xbox/controller input

**Software:** Python 3.10+, ViGEmBus-compatible virtual gamepad driver

**Python packages:**
```text
opencv-python
mediapipe
numpy
vgamepad
```

---

## 🚀 Installation

```bash
git clone https://github.com/Ankitchauhangits/gesture-steering-wheel.git
cd GamingSteering-main

python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

---

## 📁 Recommended Structure

```text
GamingSteering/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── LICENSE
├── configs/
├── assets/screenshots/
└── tests/
```

---

## 🏁 Project Status

**Implemented:** webcam input, two-hand tracking, wrist-based steering + smoothing + dead-zone, virtual Xbox controller, accel/brake gestures, tracking-loss reset, dashboard UI, simulated speedometer

**Planned:** automated unit tests, full config integration, voice control, lane-assist, cross-platform controller support

---

## 👨‍💻 Author

**Ankit Chauhan**
    Btech CSE

**Tech Stack:** Python, OpenCV, MediaPipe, NumPy, vgamepad, Virtual Xbox 360 Controller (ViGEmBus)

---

⭐ If this project helps you learn about computer vision, gesture recognition, or virtual controllers, consider giving it a star on GitHub.
