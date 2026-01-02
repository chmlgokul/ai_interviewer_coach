import json
import random
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "questions.json")

def get_question(category):
    with open(DATA_PATH, "r") as f:
        data = json.load(f)
    return random.choice(data[category])
