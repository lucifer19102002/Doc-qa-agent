import json
import os

FILE_PATH = "data/docs.json"


def save_doc(text):
    with open(FILE_PATH, "w") as f:
        json.dump({"content": text}, f)


def load_doc():
    if not os.path.exists(FILE_PATH):
        return ""
    with open(FILE_PATH, "r") as f:
        return json.load(f).get("content", "")