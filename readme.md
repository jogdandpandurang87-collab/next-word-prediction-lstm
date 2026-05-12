# Next Word Prediction using LSTM

## Project Overview
This project is an NLP-based Next Word Prediction model built using LSTM (Long Short-Term Memory) networks.

The model learns text sequences and predicts the next possible word for a given input sentence.

---

## Technologies Used
- Python
- TensorFlow
- Keras
- NumPy
- NLP

---

## Project Structure

next-word-prediction/

├── dataset/
│ └── text_data.txt
│
├── notebook/
│ └── next_word_prediction.ipynb
│
├── model/
│ ├── model.h5
│ └── tokenizer.pkl
│
├── app.py
├── requirements.txt
├── README.md

---

## Features
- Text preprocessing
- Tokenization
- Sequence generation
- LSTM model training
- Next word prediction

---

## Model Architecture
- Embedding Layer
- LSTM Layer
- Dense Output Layer

---

## How to Run

Install dependencies:

pip install -r requirements.txt

Run application:

python app.py

---

## Example

Input:

deep learning

Output:

Next word: is

---

## Future Improvements
- Train on larger datasets
- Build Streamlit web app
- Add Transformer-based model
- Deploy on Hugging Face/Render