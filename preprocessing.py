import numpy as np

def normalize_landmarks(landmarks):
    coords = np.array([[lm.x, lm.y, lm.z] for lm in landmarks])
    
    # translation — wrist becomes origin
    wrist = coords[0]
    coords = coords - wrist
    
    # finger tip and base knuckle landmark indices
    # (tip, base) pairs for each finger
    fingers = [
        (4, 1),   # thumb tip, thumb base
        (8, 5),   # index tip, index base
        (12, 9),  # middle tip, middle base
        (16, 13), # ring tip, ring base
        (20, 17)  # pinky tip, pinky base
    ]
    
    ratios = []
    for tip, base in fingers:
        tip_distance = np.linalg.norm(coords[tip])
        base_distance = np.linalg.norm(coords[base])
        if base_distance < 1e-6:
            base_distance = 1e-6
        ratios.append(tip_distance / base_distance)
    
    return np.array(ratios)  # returns 5 numbers, one per finger