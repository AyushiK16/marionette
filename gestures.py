def get_finger_states(landmarks):
    fingers = []

    fingers.append(1 if abs(landmarks[4].x - landmarks[17].x) > abs(landmarks[3].x - landmarks[17].x) else 0)

    #appending for the thumb

    for tip, base in [(8,5), (12,9), (16, 13), (20, 17)]:
        fingers.append(1 if landmarks[tip].y < landmarks[base].y else 0)
    #for other 4 fingers

    return fingers

def detect_gestures(landmarks):
    finger_states = get_finger_states(landmarks)
    print(finger_states)  # Debugging line to print the finger states
    #finger states = [thumb, index, middle, ring, pinky]

    if finger_states == [0, 0, 0, 0, 0]:
        return "play_pause"
    #fist
    elif finger_states == [0, 1, 0, 0, 0]:
        return "next_track"
    #pointy finger
    elif finger_states == [0, 0, 0, 0, 1]:
        return "previous_track"
    #pinky finger
    elif finger_states == [1, 1, 1, 1, 1]:
        return "volume_up"
    #all fingers
    elif finger_states == [0, 1, 1, 0, 0]:
        return "volume_down"
    #two fingers (index and middle)
    else:
        return None
