# 🐦 Twitter Sentiment Analysis using Python & Streamlit

**Author:** Kanishka Verma  
**Role:** AI Intern

---

## 📌 Project Overview

This project performs sentiment analysis on Twitter data using Natural Language Processing (NLP). It classifies tweets into three sentiment categories:

- 😊 Positive
- 😐 Neutral
- 😞 Negative

An interactive Streamlit application allows users to paste one tweet or upload a CSV dataset and instantly analyze sentiment with visual charts.

---

## 🚀 Features

- Twitter Sentiment Analysis
- NLP using NLTK VADER
- Streamlit Web Application
- Single-tweet and CSV batch analysis
- Xquik CSV export support for common text columns
- Sentiment Classification
- Interactive Dashboard
- Sentiment Distribution Visualization

---

## 🛠 Technologies Used

- Python
- Pandas
- NLTK (VADER)
- Streamlit
- Matplotlib
- Seaborn

---

## 📂 Dataset

Input File:

CSV file

The upload can use common tweet text columns such as `text`, `tweet`, `Tweet`, `content`, `body`, or `full_text`. This matches reviewed Xquik exports and other Twitter/X datasets.

---

## 📊 Sentiment Categories

- Positive 😊
- Neutral 😐
- Negative 😞

---

## ▶️ Installation

Clone Repository

```bash
git clone https://github.com/Kanishka0470/Twitter-Sentiment-Analysis.git
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit App

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```text
Twitter-Sentiment-Analysis/
│
├── app.py
├── Twitter_Sentiment_Analysis.ipynb
├── tweets.json
├── requirements.txt
└── README.md
```

---

## 📈 Output

The application:

- Reads CSV Twitter/X data
- Performs sentiment analysis
- Displays Positive, Neutral and Negative tweets
- Shows sentiment distribution using charts
- Downloads a scored CSV with `Sentiment` and `Score` columns

---

## 👩‍💻 Author

**Kanishka Verma**

GitHub:
https://github.com/Kanishka0470
