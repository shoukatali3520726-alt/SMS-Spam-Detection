# SMS Spam Detection using Machine Learning

An AI-powered SMS Spam Detection web application built using Python, Scikit-learn, and Flask. This project classifies text messages into two categories: **Spam** and **Ham (Normal)**.

## Project Overview

The objective of this project is to detect unwanted or fraudulent SMS messages using Machine Learning techniques.

The application uses a trained Random Forest classifier and TF-IDF text vectorization to predict whether a message is spam or legitimate.

## Features

- SMS message classification
- Text preprocessing
- TF-IDF feature extraction
- Random Forest classification
- Interactive web interface using Flask
- Real-time message prediction

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Flask
- HTML
- CSS
- JavaScript

## Machine Learning Models

The following models were trained and evaluated:

- Multinomial Naive Bayes
- Logistic Regression
- Linear Support Vector Machine
- Random Forest

**Final Model:** Random Forest Classifier

## Model Performance

| Metric | Spam Class |
|---|---:|
| Precision | 0.97 |
| Recall | 0.89 |
| F1-Score | 0.92 |

**Overall Accuracy: 98%**

Evaluation was performed on a held-out test dataset.

## Project Structure

```text
Spam_SMS_Detection/
│
├── app.py
├── spam_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── spam_proj.ipynb
├── SMSSpamCollection.xlsx
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/shoukatali3520726-alt/SMS-Spam-Detection.git
```

### 2. Open the project folder

```bash
cd SMS-Spam-Detection
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask application

```bash
python app.py
```

### 5. Open in your browser

```text
http://127.0.0.1:5000/
```

## Model Files

- `spam_model.pkl` — Trained Random Forest model.
- `tfidf_vectorizer.pkl` — Fitted TF-IDF vectorizer.

## Author

**Shoukat Ali**

Aspiring AI / Machine Learning Engineer

GitHub: [shoukatali3520726-alt](https://github.com/shoukatali3520726-alt)

## Acknowledgement

This project was developed as part of my practical Machine Learning learning journey.

If you find this project useful, consider giving it a ⭐ on GitHub.