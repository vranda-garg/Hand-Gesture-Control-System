# 🤖 Hand Gesture Control System

## 📌 1. Project Overview

This project combines **Computer Vision and Embedded Systems** to recognize hand gestures in real time and control electronic components using an Arduino Uno.

## 📝 2. Project Description

The system uses a webcam to capture hand movements and processes the video using Python, OpenCV, and MediaPipe.

MediaPipe detects 21 hand landmarks, which help identify the position of individual fingers. Based on the detected finger positions, Python generates gesture data and sends it to Arduino Uno through serial communication.

Arduino processes the received data to perform the corresponding control operations.

## ✨ 3. Features

- 🎥 Real-time hand detection using a webcam.
- 🖐️ Detection of 21 hand landmarks using MediaPipe.
- 👆 Recognition of individual finger positions.
- 🔄 Communication between Python and Arduino.
- 📡 Serial data transmission using PySerial.
- ⚡ Touchless interaction with electronic hardware.

## 🔌 4. Components Used

- Arduino Uno
- Webcam
- USB Cable
- LEDs / Output Components
- Breadboard and Jumper Wires 

## 💻 5. Software and Tools Used

- 🐍 Python – Main programming language.
- 👁️ OpenCV – Video capture and image processing.
- 🖐️ MediaPipe – Hand landmark detection.
- 🔢 NumPy – Numerical operations.
- 🔗 PySerial – Serial communication between Python and Arduino.
- ⚙️ Arduino IDE – Writing and uploading Arduino code.
- 💻 VS Code – Python code development.

## ⚙️ 6. Working Principle

1. The webcam captures live video of the user's hand.
2. OpenCV captures and processes the video frames.
3. MediaPipe detects the hand and identifies 21 landmarks.
4. Python analyzes landmark positions to determine which fingers are raised or lowered.
5. The recognized finger states are converted into digital values (0 and 1).
6. These values are transmitted to Arduino Uno through serial communication.
7. Arduino receives the data and performs the corresponding output operation.

## 🧠 7. Algorithm

1. Start the program.
2. Initialize the webcam.
3. Establish serial communication with Arduino Uno.
4. Capture video frames continuously.
5. Detect hand landmarks using MediaPipe.
6. Identify the position of each finger.
7. Generate finger-state values.
8. Send gesture data to Arduino through the serial port.
9. Arduino processes the received data.
10. Perform the corresponding control operation.
11. Repeat the process until the program is terminated.

## 🚀 8. How to Run This Project

### Prerequisites
- Python installed on your computer.
- Arduino IDE installed.
- Arduino Uno connected through USB.
- A working webcam.

### Step 1: Clone the Repository

```bash
git clone https://github.com/vranda-garg/HandGesture.git
```

### Step 2: Navigate to the Project Folder

```bash
cd HandGesture
```

### Step 3: Install Required Libraries

```bash
pip install opencv-python mediapipe numpy pyserial
```

### Step 4: Upload Arduino Code

- Open the `.ino` file in Arduino IDE.
- Select Arduino Uno as the board.
- Select the correct COM port.
- Upload the code.

### Step 5: Configure Serial Communication

Make sure the COM port and baud rate in the Python code match the Arduino configuration.

### Step 6: Run the Python Program

```bash
python hand_gesture.py
```

Show your hand in front of the webcam and perform different gestures.

## 🎯 9. Expected Outcomes

- Successful real-time hand detection.
- Identification of individual finger positions.
- Recognition of hand gestures.
- Successful serial communication between Python and Arduino.
- Corresponding hardware response based on detected gestures.

## 🌍 10. Applications

- Touchless device control.
- Human-Computer Interaction (HCI).
- Assistive technology.
- Smart home automation.
- Robotics and automation systems.
- Gesture-based electronic control.

## ✅ 11. Advantages

- Contactless operation.
- Real-time gesture detection.
- Low-cost hardware implementation.
- Easy integration with Arduino-based systems.
- Combines Computer Vision with Embedded Systems.
- Can be extended for multiple applications.

## 🔮 12. Future Improvements

- Recognition of more complex hand gestures.
- Wireless communication between computer and Arduino.
- Integration with robotic arms.
- Control of multiple electronic devices.
- Improved gesture recognition accuracy.
- Development of a standalone gesture-control system.
---

⭐ If you find this project interesting, consider giving it a star!