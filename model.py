from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import numpy as np
import pickle

# Load model
model = load_model("model/model.h5")

# Load tokenizer
with open("model/tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

# Input text
text = "deep learning"

# Convert text to sequence
token_list = tokenizer.texts_to_sequences([text])[0]

# Pad sequence
token_list = pad_sequences([token_list], maxlen=3, padding='pre')

# Predict next word
predicted = np.argmax(model.predict(token_list), axis=-1)

# Find predicted word
for word, index in tokenizer.word_index.items():
    if index == predicted:
        print("Next word:", word)
        break