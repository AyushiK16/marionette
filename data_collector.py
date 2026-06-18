import cv2
import mediapipe as mp
import csv
import os
from preprocessing import normalize_landmarks

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

DATA_FILE = "gesture_data.csv"

def collect_gesture(gesture_name, num_samples=50):
    cap = cv2.VideoCapture(1)  # using your working camera index
    collected = 0

    # create file with header if it doesn't exist yet
    file_exists = os.path.isfile(DATA_FILE)
    f = open(DATA_FILE, "a", newline="")
    writer = csv.writer(f)
    if not file_exists:
        header = [f"coord_{i}" for i in range(63)] + ["label"]
        writer.writerow(header)

    print(f"Get ready to perform '{gesture_name}'. Press SPACE to capture each sample, 'q' to quit early.")

    while cap.isOpened() and collected < num_samples:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        cv2.putText(frame, f"{gesture_name}: {collected}/{num_samples} (SPACE to capture)",
                    (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow("Data Collector", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord(' ') and result.multi_hand_landmarks:
            normalized = normalize_landmarks(result.multi_hand_landmarks[0].landmark)
            writer.writerow(list(normalized) + [gesture_name])
            collected += 1
            print(f"Captured {collected}/{num_samples}")
        elif key == ord('q'):
            break

    f.close()
    cap.release()
    cv2.destroyAllWindows()
    print(f"Done collecting '{gesture_name}'")