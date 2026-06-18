import cv2
import mediapipe as mp
from gestures import detect_gestures
from spotify_controller import play_pause, next_track, previous_track, volume_up, volume_down
import time

# mediapipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# action map
ACTION_MAP = {
    "play_pause": play_pause,
    "next_track": next_track,
    "previous_track": previous_track,
    "volume_up": volume_up,
    "volume_down": volume_down
}

# debounce setup
last_action_time = 0
DEBOUNCE_SECONDS = 2
last_gesture = None

cap = cv2.VideoCapture(1)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            gesture = detect_gestures(hand_landmarks.landmark)
            current_time = time.time()

            if gesture and gesture != last_gesture:
                if current_time - last_action_time > DEBOUNCE_SECONDS:
                    ACTION_MAP[gesture]()
                    last_action_time = current_time
                    last_gesture = gesture

            cv2.putText(frame, gesture or "unknown", (10, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    else:
        last_gesture = None
        cv2.putText(frame, "no hand", (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Marionette", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()