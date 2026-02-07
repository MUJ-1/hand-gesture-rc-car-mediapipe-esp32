🖐️ Hand Gesture Controlled RC Car (MediaPipe + ESP32 + Bluetooth)

A real-time human–robot interaction system where an RC car is controlled using hand gestures captured from a laptop camera. Hand landmarks are detected using MediaPipe, interpreted into motion commands, transmitted over Bluetooth serial, and executed by an ESP32-based RC car.

This project integrates computer vision, gesture logic, serial communication, and embedded motor control into a complete robotics pipeline.

🧠 System Flow
Laptop Camera
   ↓
MediaPipe Hand Landmarks (21 points)
   ↓
Finger Counting + Thumb Direction Logic
   ↓
Character Command over Bluetooth Serial
   ↓
ESP32 Motor Control
   ↓
RC Car Motion

🎮 Gesture Logic Implemented

Your control is based on two mechanisms:

1) Finger Counting (Thumb Closed)
Fingers Up	Command	Action
3	F	Forward
2	B	Backward
4	S	Stop
2) Thumb Direction (when above condition not met)

Thumb displacement relative to its base joint determines turning/rolling:

Thumb Movement	Command	Action
Up	C	Right Roll (right motors off)
Down	A	Left Roll (left motors off)
Left	R	Turn Right
Right	L	Turn Left
🔤 Serial Command Protocol

Single character commands are sent to ESP32:

F → Forward
B → Backward
L → Left
R → Right
S → Stop
A → Left Roll
C → Right Roll
Q → Quit

🛠️ Technologies Used

Vision & Gesture Detection

Python

OpenCV

MediaPipe

Custom HandTrackingModule

Communication

PySerial Bluetooth communication

Embedded System

ESP32

Motor driver + DC motors

📂 Repository Structure
.
├── rc_blt.py              # Laptop vision + gesture + bluetooth sender
├── Gesture_RC_Car.ino    # ESP32 firmware for motor control
└── README.md

▶️ Running the System
1) ESP32 Side

Upload Gesture_RC_Car.ino using Arduino IDE

Pair ESP32 Bluetooth with laptop

2) Laptop Side

Install dependencies:

pip install opencv-python mediapipe pyserial numpy


Update COM port inside rc_blt.py:

PORT = "COM21"
BAUD = 115200


Run:

python rc_blt.py

📸 Output Visualization

The system overlays on video:

Total fingers detected

Current FPS

Interpreted gesture/command

Thumb displacement values (for debugging)

A video of the session is also recorded (gesture_rc_2.mp4).

🎯 What This Project Demonstrates

Real-time hand landmark processing

Gesture interpretation using geometric relations of landmarks

Low-latency Bluetooth serial control

Integration of perception with embedded actuation

Practical human–robot interaction without wearable devices

🔮 Possible Improvements

Replace Bluetooth with WiFi for longer range

Add speed control using gesture intensity

Add obstacle avoidance sensors

Improve gesture robustness using temporal filtering

👤 Author

Muhammad Umair Javed
Mechatronics Engineer | Robotics & Robot Perception Enthusiast
