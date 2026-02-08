# AI-Based Sentiment Analyzer

This is a beginner-level AI project that analyzes user text and predicts whether the sentiment is **Positive**, **Negative**, or **Neutral** using Natural Language Processing (NLP).

The project is implemented using **Python**, **Flask**, and **Hugging Face Transformers**.

---

## 📌 Project Objective
To build a simple AI-based web application that accepts user input and displays the sentiment with a confidence score and a visual report.

---

## 🛠 Technologies Used
- Python
- Flask
- Transformers (Hugging Face)
- Torch
- Matplotlib

---

## 📁 Project Structure

AI-Based-Sentiment-Analyzer/
│
├── app.py
├── sentiment_model.py
├── database.py
├── requirements.txt
├── README.md
│
├── templates/
│ └── index.html
│
└── static/
└── report.png

Common Error & Solution
Error:
FileNotFoundError: 'static/report.png'

Solution:

✔ Make sure the static folder exists
✔ Run the program again using:

python app.py
