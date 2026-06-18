from data_collector import collect_gesture
from config import AVAILABLE_ACTIONS, add_gesture_mapping, delete_gesture_mapping, load_config
import os

DATA_FILE = "gesture_data.csv"

def list_gestures():
    if not os.path.isfile(DATA_FILE):
        print("No gestures trained yet.")
        return

    import csv
    labels = set()
    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            labels.add(row["label"])

    if not labels:
        print("No gestures trained yet.")
    else:
        config = load_config()
        print("Trained gestures:")
        for label in labels:
            action = config.get(label, "no action mapped")
            print(f"  - {label} → {action}")

def delete_gesture(gesture_name):
    if not os.path.isfile(DATA_FILE):
        print("No data file found.")
        return

    import csv
    rows = []
    with open(DATA_FILE, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            if row[-1] != gesture_name:
                rows.append(row)

    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    print(f"Deleted all samples for '{gesture_name}'")

def main_menu():
    while True:
        print("\nMarionette CLI")
        print("1. Train new gesture")
        print("2. List gestures")
        print("3. Delete gesture")
        print("4. Run live recognition")
        print("5. Exit")

        choice = input("> ")

        if choice == "1":
            name = input("Gesture name: ")

            print("\nAvailable actions:")
            for i, action in enumerate(AVAILABLE_ACTIONS):
                print(f"  {i+1}. {action}")

            action_choice = input("Pick an action (1-5): ")
            try:
                action = AVAILABLE_ACTIONS[int(action_choice) - 1]
            except (ValueError, IndexError):
                print("Invalid choice, try again.")
                continue

            collect_gesture(name)
            add_gesture_mapping(name, action)
            print(f"Mapped '{name}' → {action}")

        elif choice == "2":
            list_gestures()

        elif choice == "3":
            name = input("Gesture name to delete: ")
            delete_gesture(name)
            delete_gesture_mapping(name)

        elif choice == "4":
            from recognize import run_recognition
            run_recognition()

        elif choice == "5":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()