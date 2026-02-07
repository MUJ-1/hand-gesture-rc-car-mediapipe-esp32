# Hand Gesture Controlled RC Car  
**MediaPipe + ESP32 + Bluetooth**

Real-time control of an RC car using hand gestures captured from a laptop webcam.  
Hand landmarks are detected with **MediaPipe**, interpreted into motion commands, sent over Bluetooth Serial, and executed by an **ESP32**-based car.

https://github.com/MUJ-1/hand-gesture-rc-car-mediapipe-esp32

## System Flow
Laptop Camera

MediaPipe Hands (21 landmarks)

Gesture Logic (finger count + thumb direction)

Single-character command via Bluetooth

ESP32 → Motor Driver → DC Motors → RC Car Motion

## Gesture Controls

### 1. Finger Count Mode (Thumb closed / tucked)

| Fingers Up | Command | Action    |
|------------|---------|-----------|
| 3          | `F`     | Forward   |
| 2          | `B`     | Backward  |
| 4          | `S`     | Stop      |

### 2. Thumb Direction Mode (when finger count rule doesn't match)

| Thumb Direction (relative to base joint) | Command | Action            |
|-------------------------------------------|---------|-------------------|
| Up                                        | `C`     | Right Roll        |
| Down                                      | `A`     | Left Roll         |
| Left                                      | `R`     | Turn Right        |
| Right                                     | `L`     | Turn Left         |

**Global:**  
`Q` → Quit / Emergency Stop

## Serial Command Protocol

Single ASCII characters sent over Bluetooth:

- `F` → Forward  
- `B` → Backward  
- `L` → Turn Left  
- `R` → Turn Right  
- `S` → Stop  
- `A` → Left Roll (right motors off)  
- `C` → Right Roll (left motors off)  
- `Q` → Quit

## Tech Stack

- **Vision & Gesture**  
  Python · OpenCV · MediaPipe · Custom HandTrackingModule

- **Communication**  
  PySerial (Bluetooth Classic serial profile)

- **Embedded**  
  ESP32 · L298N / similar motor driver · DC geared motors

## Repository Structure
hand-gesture-rc-car/

├── rc_blt.py &emsp;&emsp;             # Laptop side: camera + gesture detection + Bluetooth sender

├── Gesture_RC_Car.ino &emsp;&emsp;      # ESP32 firmware: motor control & command parsing

├── README.md &emsp;&emsp;

└── (generated) gesture_rc_*.mp4 &emsp;&emsp;   # demo recordings

## How to Run

### 1. ESP32 Setup

1. Open `Gesture_RC_Car.ino` in Arduino IDE
2. Select your ESP32 board and port
3. Upload the sketch
4. Pair the ESP32 Bluetooth device with your computer (usually appears as "ESP32_..." or custom name)

### 2. Laptop / PC Setup

#### Install Dependencies
```bash
pip install opencv-python mediapipe pyserial numpy
```

#### Configure Port
Edit the port settings in `rc_blt.py`:
```python
PORT = "COM21"          # Windows: "COMx" • Linux/macOS: "/dev/rfcomm0" or "/dev/tty..."
BAUD = 115200
```

#### Launch
```bash
python rc_blt.py
```

### What You’ll See
- Live video feed with overlays
- Number of fingers detected
- Current FPS
- Recognized gesture/command
- Thumb displacement debug values
- Automatic session recording (`gesture_rc_*.mp4`)

### Key Learning Outcomes
- Real-time hand landmark detection & geometric gesture interpretation
- Low-latency Bluetooth serial robot control
- Seamless integration of CV perception with embedded actuation
- Touchless human–robot interface (no wearables)

### Possible Improvements
- Switch to Wi-Fi (ESP-NOW / WebSocket) for better range
- Variable speed via palm openness or finger extension ratio
- Add ultrasonic / ToF obstacle avoidance
- Temporal smoothing / command debounce for jitter reduction
- Multi-user gesture calibration

### Author
**Muhammad Umair Javed**  
Mechatronics Engineer | Robotics & Robot Perception Enthusiast

⭐ Feel free to star the repo if you like the project!
