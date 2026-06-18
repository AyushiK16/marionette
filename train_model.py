import csv
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

DATA_FILE = "gesture_data.csv"
MODEL_FILE = "gesture_model.pkl"

def load_data():
    X = []
    y = []

    with open(DATA_FILE, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            coords = [float(val) for val in row[:-1]]  # all columns except label
            label = row[-1]
            X.append(coords)
            y.append(label)

    return np.array(X), np.array(y)

def train_model():
    X, y = load_data()

    unique_labels = set(y)
    print(f"Loaded {len(X)} samples across {len(unique_labels)} gestures: {unique_labels}")

    if len(unique_labels) < 2:
        print("Need at least 2 different gestures to train a classifier.")
        return

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = KNeighborsClassifier(n_neighbors=3)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Test accuracy: {accuracy * 100:.2f}%")

    with open(MODEL_FILE, "wb") as f:
        pickle.dump(model, f)

    print(f"Model saved to {MODEL_FILE}")

if __name__ == "__main__":
    train_model()