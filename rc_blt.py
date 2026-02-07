import cv2
import numpy as np
import time
import HandTrackingModule as htm
import mediapipe as mp
import serial


PORT = "COM21"       # CHANGE THIS
BAUD = 115200

try:
    bt = serial.Serial(PORT, BAUD, timeout=1)
    print("Connected to ESP32 Car")
except:
    print("Bluetooth connection failed")
    exit()

time.sleep(2)

position_dict = {
    "Forward": "F",
    "Backward": "B",
    "Left": "L",
    "Right": "R",
    "Stop": "S",
    "Right_Roll": "C",
    "Left_Roll": "A",
    "Quit": "Q"
}




wCam, hCam = 1040, 740
cTime = 0
pTime = 0
detector = htm.HandDetector(max_num_hands=1)

thumb = 4
position = "Stop"
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
fps_value = 20
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter("gesture_rc_2.mp4", fourcc, fps_value, (wCam, hCam))
if not out.isOpened():
  print("Video writer failed!")


totalfingers = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break    
    frame = detector.findHands(frame, draw=True)
    lm_list = detector.findPosition(frame, draw=True)
    frame = cv2.flip(frame, 1)  # Flip the frame for better visualization
    position = "Stop" # Reset position each frame
    # Count fingers only when thumb is closed
    tipIds = [8, 12, 16, 20] # Not taking thumb
    fingers = []
    totalFingers = 0

    # Count the fingers up
    if len(lm_list) != 0:
       for id in range(0, len(tipIds)):
            if lm_list[tipIds[id]][2] < lm_list[tipIds[id] - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        # Control Logic
       totalFingers = fingers.count(1)
       thumbClosed = (lm_list[thumb][2] > lm_list[5][2]) or (lm_list[thumb][2] > lm_list[9][2]) or (lm_list[thumb][2] > lm_list[13][2]) or (lm_list[thumb][2] > lm_list[17][2])
       if (totalFingers == 2) & thumbClosed:
            position = "Backward"
       elif (totalFingers == 3) & thumbClosed:
           position = "Forward"
       elif (totalFingers == 4) & thumbClosed:
            position = "Stop"
       else:
           thumb_x, thumb_y = lm_list[thumb][1], lm_list[thumb][2]
           b_thumb_x, b_thumb_y = lm_list[thumb - 1][1], lm_list[thumb - 1][2]
           diff_x = int(thumb_x - b_thumb_x)
           diff_y = int(thumb_y - b_thumb_y)
           toler = 20
           thresh = 40
           cv2.putText(frame, f'{diff_x, diff_y}', (250, 40), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

           if diff_y > -thresh & abs(diff_x) < toler:   # Thumbs Up --> Right ROll, Right side of motors Getting 0 PWM
                position = "Right_Roll"

           elif diff_y < thresh & abs(diff_x) < toler:   # Thumbs Down --> Left Roll, Left side of motors Getting 0 PWM
                position = "Left_Roll"

           elif diff_x < -thresh & abs(diff_y) < toler:   # Thumbs Left --> Left
                position = "Right"
           elif diff_x > thresh & abs(diff_y) < toler:   # Thumbs Right --> Right
                position = "Left" 
           
    bt.write(position_dict[position].encode())       
    cTime = time.time()
    fps = 1/(cTime - pTime)
    pTime = cTime
    
    cv2.putText(frame, f'{totalFingers}', (480, 40), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
    cv2.putText(frame, f'FPS: {str(int(fps))}', (100, 40), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
    cv2.putText(frame, position, (650, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 355, 0), 3)
    cv2.imshow('Image', frame)
    frame = cv2.resize(frame, (wCam, hCam))
    out.write(frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break 
out.release()
cap.release()
cv2.destroyAllWindows()