import json
import os

CONFIG_FILE = "gesture_config.json"

AVAILABLE_ACTIONS = [
    "play_pause",
    "next_track",
    "previous_track",
    "volume_up",
    "volume_down"
]

def load_config():
    if not os.path.isfile(CONFIG_FILE):
        return {}
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

def add_gesture_mapping(gesture_name, action):
    config = load_config()
    config[gesture_name] = action
    save_config(config)

def delete_gesture_mapping(gesture_name):
    config = load_config()
    if gesture_name in config:
        del config[gesture_name]
        save_config(config)