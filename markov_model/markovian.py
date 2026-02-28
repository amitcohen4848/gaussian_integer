import markovify
import os
import re
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEXT_PATH = os.path.join(BASE_DIR, "jokes.txt")

with open(TEXT_PATH, encoding="utf-8") as f:
    text = f.read()

# ---- CLEAN TEXT ----
text = text.replace("“", '"').replace("”", '"')
text = text.replace("’", "'")
text = re.sub(r'[^\x00-\x7F]+', ' ', text)
text = re.sub(r'\s+', ' ', text)
text = text.strip()

# ---- BUILD MODEL ONCE ----
STATE_SIZE = 2
text_model = markovify.Text(text, state_size=STATE_SIZE)

# ---- EXTRACT VALID START STATES FROM MODEL ----
# Only states that start with BEGIN token
BEGIN = "___BEGIN__"

valid_starts = [
    state for state in text_model.chain.model.keys()
    if state[0] == BEGIN
]

# If for some reason none found, fallback safely
if not valid_starts:
    valid_starts = list(text_model.chain.model.keys())


# ---- GENERATE ----
def generate_joke():
    sentences = []


    start_tuple = random.choice(valid_starts)

    # remove BEGIN token before joining
    start_words = start_tuple[1:]
    start_string = " ".join(start_words)

    try:
        sentence = text_model.make_sentence_with_start(
            start_string,
            strict=False,
            tries=200
            )
    except Exception:
        sentence = None

    if not sentence:
        sentence = text_model.make_sentence(tries=200)

    if sentence:
        sentences.append(sentence)

    joke = " ".join(sentences)

    if not joke:
        joke = "Gaussian humor diverged."

    return joke

print(generate_joke())