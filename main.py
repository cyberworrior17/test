import cv2
import time
import sys
import mediapipe as mp
import numpy as np

# ====== INIT MEDIAPIPE ======
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# ====== CAMERA ======
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Camera haifunguki")
    sys.exit()

# ====== VISUAL SETTINGS ======
GREEN = (0, 255, 0)
FONT = cv2.FONT_HERSHEY_SIMPLEX

detected = False
detect_time = 0

def hacker_type(text, frame, y):
    for i in range(1, len(text) + 1):
        frame_copy = frame.copy()
        cv2.putText(frame_copy, text[:i], (30, y), FONT, 0.9, GREEN, 2)
        cv2.imshow("HAND SCANNER", frame_copy)
        cv2.waitKey(40)

# ====== FULLSCREEN WINDOW ======
cv2.namedWindow("HAND SCANNER", cv2.WINDOW_NORMAL)
cv2.setWindowProperty("HAND SCANNER", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

# ====== MAIN LOOP ======
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    cv2.putText(frame, "SCAN YOUR HAND", (30, 40), FONT, 1, GREEN, 2)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

        if not detected:
            detected = True
            detect_time = time.time()

    # delay ya second 1
    if detected and time.time() - detect_time > 1:
        frame[:] = 0  # clear screen (black)
        cv2.imshow("HAND SCANNER", frame)
        cv2.waitKey(300)

        hacker_type("MRVIRUS HAND DETECTED", frame, 200)
        hacker_type("ACCESS GRANTED", frame, 240)
        hacker_type("WELCOME DANGEROUS HACKER MR.VIRUS", frame, 280)
        hacker_type("INSTAGRAM: @uknown_virus404x", frame, 320)
        hacker_type("SYSTEM UNLOCKED", frame, 360)

        cv2.waitKey(2000)
        break

    cv2.imshow("HAND SCANNER", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

# ====== CLEANUP ======
cap.release()
cv2.destroyAllWindows()
