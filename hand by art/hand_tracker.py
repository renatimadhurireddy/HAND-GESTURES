import cv2
import mediapipe as mp

class HandTracker:
    def __init__(self, detection_conf=0.8, track_conf=0.8):
        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(
            min_detection_confidence=detection_conf,
            min_tracking_confidence=track_conf
        )
        self.mpDraw = mp.solutions.drawing_utils

    def find_hands(self, img):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)
        return img

    def get_positions(self, img):
        lmList = []
        if self.results.multi_hand_landmarks:
            for hand in self.results.multi_hand_landmarks:
                for id, lm in enumerate(hand.landmark):
                    h, w, _ = img.shape
                    lmList.append((id, int(lm.x * w), int(lm.y * h)))
        return lmList
