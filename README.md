# 🤖 AI-Powered Customer Complaint Classification & Intelligent Ticket Routing

An NLP-based web application that automatically classifies customer complaints into predefined categories and intelligently routes them to the appropriate department. The system leverages Machine Learning to reduce manual effort, improve response time, and streamline customer support operations.

---

## 📌 Overview

Customer support teams receive thousands of complaints every day. Manually categorizing and routing these complaints is time-consuming and prone to human error.

This project automates the process using **Natural Language Processing (NLP)** and **Machine Learning**, allowing users to enter complaint text and instantly receive the predicted complaint category.

---

## ✨ Features

- 📝 Customer complaint classification
- 🤖 Machine Learning prediction using NLP
- 📊 TF-IDF text vectorization
- ⚡ Logistic Regression classifier
- 🌐 Interactive Flask web application
- 📂 Pre-trained model for instant predictions
- 📈 Classification report and accuracy evaluation

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF Vectorization |
| Framework | Flask |
| Data Processing | Pandas |
| Model | Logistic Regression |
| Model Persistence | Joblib |
| Frontend | HTML, CSS |

---

## 📁 Project Structure

```
AI-Powered-Customer-Complaint-Classification/
│
├── dataset/
│   ├── complaints.csv
│   ├── cleaned_complaints.csv
│   └── clean_dataset.py
│
├── templates/
│   └── index.html
│
├── app.py
├── train.py
├── predict.py
├── model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/fathimanahla/AI-Powered-Customer-Complaint-Classification.git
```

### 2. Navigate to the project

```bash
cd AI-Powered-Customer-Complaint-Classification
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🧠 Machine Learning Workflow

```
Customer Complaint
        │
        ▼
Data Cleaning
        │
        ▼
TF-IDF Vectorization
        │
        ▼
Logistic Regression
        │
        ▼
Complaint Category Prediction
        │
        ▼
Display Result in Flask Web App
```

---

## 📊 Model Details

### Algorithm Used

- Logistic Regression

### NLP Technique

- TF-IDF (Term Frequency–Inverse Document Frequency)

### Train-Test Split

- 80% Training
- 20% Testing

### Libraries Used

- Scikit-learn
- Pandas
- Joblib
- Flask

---

## 📷 Application Preview

> Add screenshots here after uploading them.

### Home Page

```
screenshots/home.png
```

### Prediction Result

```
screenshots/prediction.png
```

---

## 🚀 Future Enhancements

- 🔹 BERT-based text classification
- 🔹 Multi-language complaint support
- 🔹 Sentiment analysis
- 🔹 Deep Learning models (LSTM/Bi-LSTM)
- 🔹 Email notification system
- 🔹 Admin dashboard with analytics
- 🔹 Deployment on Render or Railway

---

🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Natural Language Processing
- Text preprocessing
- Feature extraction using TF-IDF
- Machine Learning model training
- Flask web development
- Model serialization using Joblib
- End-to-end deployment workflow

---

## 👩‍💻 Author

**Fathima Nahla**

Final Year B.Tech – Artificial Intelligence & Machine Learning

- GitHub: https://github.com/fathimanahla
- LinkedIn: *(Add your LinkedIn URL here)*

---

## ⭐ If you found this project useful

Give this repository a ⭐ on GitHub!

It motivates me to build and share more AI/ML projects.
