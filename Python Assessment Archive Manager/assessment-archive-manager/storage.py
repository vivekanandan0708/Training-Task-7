import json
import os

class Storage:
    def __init__(self, file_path):
        self.file_path = file_path
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump([], f)

    def read(self):
        try:
            with open(self.file_path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def write(self, data):
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)