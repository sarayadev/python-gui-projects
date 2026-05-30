import pandas
from random import choice
import os

BASE_DIR = os.path.dirname(__file__)

def load_words():
    file_path = os.path.join(BASE_DIR, "words_to_learn.csv")

    try:
        data = pandas.read_csv(file_path)
    except FileNotFoundError:
        file_path = os.path.join(BASE_DIR, "french_words.csv")
        data = pandas.read_csv(file_path)

    return data.to_dict("records")


def get_random_card(words):
    return choice(words)