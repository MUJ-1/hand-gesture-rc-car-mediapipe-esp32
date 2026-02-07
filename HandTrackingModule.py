import cv2
import mediapipe as mp
import time
import math

class HandDetector():
    def __init__(self, static_image_mode=False,
               max_num_hands=2,
               model_complexity=1,
               min_detection_confidence=0.5,
               min_tracking_confidence=0.5):
        
        self.mode = static_image_mode
        self.maxHands = max_num_hands
        self.model_cmplx = model_complexity
        self.detectionCon = min_detection_confidence
        self.trackCon = min_tracking_confidence

        self.mp_hand = mp.solutions.hands
        self.hand = self.mp_hand.Hands(
                static_image_mode=self.mode,
                max_num_hands=self.maxHands,
                model_complexity=self.model_cmplx,
                min_detection_confidence=self.detectionCon,
                min_tracking_confidence=self.trackCon
               )
        self.mpDraw = mp.solutions.drawing_utils   
        self.tipIds = [3, 8, 12, 16, 20]     
        
    def findHands(self, frame, draw = True):
        imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.results = self.hand.process(imgRGB)

        if self.results.multi_hand_landmarks:
            for handlms in self.results.multi_hand_landmarks:
                if draw:                                    
                    self.mpDraw.draw_landmarks(
                        frame, 
                        handlms, 
                        self.mp_hand.HAND_CONNECTIONS,
                        self.mpDraw.DrawingSpec(color = (255, 0, 0)),
                        self.mpDraw.DrawingSpec((0, 255, 0))
                    )
        return frame
    
    def handedness(self):
        hand = "No Hand"
        if self.results.multi_hand_landmarks:
            hand = self.results.multi_handedness[0].classification[0].label
        return hand 
        
    def findPosition(self, frame, draw = True):
            self.lm_list = []
            if self.results.multi_hand_landmarks:
                myHand = self.results.multi_hand_landmarks[0]
                for id, lms in enumerate(myHand.landmark):
                    h, w, _ = frame.shape
                    cx, cy = int(w*lms.x), int(h*lms.y)
                    self.lm_list.append((id, cx, cy))
                    if draw:
                        cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
            
            return self.lm_list
    
    def findDistance(self, img, p1, p2, draw = True, r = 10, t = 2):
        x1, y1 = self.lm_list[p1][1:]
        x2, y2 = self.lm_list[p2][1:]
        cx, cy = (x1 + x2)//2 , (y1 + y2)//2
        if draw:
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), t)
            cv2.circle(img, (x1, y1), r, (255, 0, 255), -1)
            cv2.circle(img, (x2, y2), r, (255, 0, 255), -1)
            cv2.circle(img, (cx, cy), r, (0, 0, 255), -1)
        length = math.hypot(x2 - x1, y2 - y1)
        return length, img, [x1, y1, x2, y2, cx, cy]

    def fingersUp (self):
        fingers = []
        if len(self.lm_list) != 0:
            if self.lm_list[self.tipIds[0]][1] > self.lm_list[self.tipIds[0] - 1][1]:
                    fingers.append(1) 
            else:
                fingers.append(0)
            for id in range(1, 5):
                    if self.lm_list[self.tipIds[id]][2] < self.lm_list[self.tipIds[id] - 2][2]:
                        fingers.append(1)
                    else:
                        fingers.append(0)
        return fingers
    

def main():
    cTime = 0
    pTime = 0
    detector = HandDetector()
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = detector.findHands(frame)
        lml_list = detector.findPosition(frame)
        if len(lml_list) != 0:
            print(lml_list[3])
        cTime = time.time()
        fps = 1/(cTime - pTime)
        pTime = cTime
        cv2.putText(frame, str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (234, 9, 249), 2)
        cv2.imshow('Image', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break 
    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()






    