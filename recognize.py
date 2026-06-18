import cv2
import mediapipe as mp
import pickle
import time
from preprocessing import normalize_landmarks
from spotify_controller import play_pause, next_track, previous_track, volume_up, volume_down
from config import load_config

MODEL_FILE = "gesture_model.pkl"
CONFIDENCE_THRESHOLD = 0.7
DEBOUNCE_SECONDS = 2

ACTION_FUNCTIONS = {
    "play_pause": play_pause,
    "next_track": next_track,
    "previous_track": previous_track,
    "volume_up": volume_up,
    "volume_down": volume_down
}

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

def load_model():
    with open(MODEL_FILE, "rb") as f:
        return pickle.load(f)

def run_recognition():
    model = load_model()
    config = load_config()
    cap = cv2.VideoCapture(1)

    last_action_time = 0
    last_gesture = None

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        label_text = "no hand"

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                normalized = normalize_landmarks(hand_landmarks.landmark)
                probabilities = model.predict_proba([normalized])[0]
                best_idx = probabilities.argmax()
                confidence = probabilities[best_idx]
                predicted_label = model.classes_[best_idx]

                if confidence >= CONFIDENCE_THRESHOLD:
                    label_text = f"{predicted_label} ({confidence*100:.0f}%)"
                    current_time = time.time()

                    if predicted_label != last_gesture:
                        if current_time - last_action_time > DEBOUNCE_SECONDS:
                            action_name = config.get(predicted_label)
                            action_fn = ACTION_FUNCTIONS.get(action_name)
                            if action_fn:
                                action_fn()
                            last_action_time = current_time
                            last_gesture = predicted_label
                else:
                    label_text = f"unsure ({confidence*100:.0f}%)"
                    last_gesture = None
        else:
            last_gesture = None

        cv2.putText(frame, label_text, (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.imshow("Marionette V2", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_recognition()