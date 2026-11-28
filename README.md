# 📩 SMS Spam Detection using Machine Learning

An interactive Machine Learning web application that classifies SMS messages as **Spam** or **Ham (Normal)** using a Random Forest Classifier and TF-IDF Vectorization.

## 🚀 Project Overview

The purpose of this project is to identify unwanted, fraudulent, and promotional SMS messages using Machine Learning.

Users can enter any SMS message and receive an instant prediction through an interactive Streamlit web application.

## ✨ Features

- Real-time SMS classification
- Text preprocessing
- TF-IDF feature extraction
- Random Forest classification
- Interactive Streamlit web interface
- Spam and Ham detection

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Streamlit
- Pickle

## 🤖 Machine Learning Models

I trained and evaluated the following Machine Learning algorithms:

1. Multinomial Naive Bayes
2. Logistic Regression
3. Linear Support Vector Machine (SVM)
4. Random Forest Classifier

**Final Selected Model:** Random Forest Classifier

## 📊 Model Performance

Overall Accuracy: **98%**

| Metric | Spam Class |
|---|---:|
| Precision | 0.97 |
| Recall | 0.89 |
| F1-Score | 0.92 |

Evaluation was performed on a held-out test dataset.

## 📁 Project Structure

```text
Spam_SMS_Detection/
│
├── app.py
├── spam_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── spam_proj.ipynb
├── SMSSpamCollection.xlsx
└── README.md
```

## ⚙️ Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/shoukatali3520726-alt/SMS-Spam-Detection.git
```

### 2. Navigate to the project directory

```bash
cd SMS-Spam-Detection
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

### 5. Open in your browser

```text
http://localhost:8501
```

## 📦 Model Files

- `spam_model.pkl` — Trained Random Forest classifier.
- `tfidf_vectorizer.pkl` — Fitted TF-IDF vectorizer.

## 👨‍💻 Author

**Shoukat Ali**

Aspiring AI / Machine Learning Engineer

GitHub: [shoukatali3520726-alt](https://github.com/shoukatali3520726-alt)

## 🙌 Acknowledgement

This project is part of my practical Machine Learning learning journey, where I explored text preprocessing, feature extraction, model training, evaluation, and deployment.

If you find this project useful, please give it a ⭐ on GitHub!