# 💰 Loan Approval Prediction System

Machine Learning project to predict whether a loan application will be approved or rejected based on applicant details.

Includes a Streamlit web application for real-time prediction.

---

## 🚀 Features

- Predict Loan Approval Status
- Real-time Streamlit App
- Multiple ML Models Comparison
- Hyperparameter Tuning
- FastAPI Support

---

## 📁 Dataset

Dataset: `loan_data.csv`

### Features
- Married
- Applicant Income
- Education
- Loan Amount
- Credit History

### Target
- Loan Status (Approved / Rejected)

---

## 🤖 Models Used

| Model | Accuracy |
|-------|----------|
| Logistic Regression | **85.48%** |
| SVC | **85.48%** |
| KNN | 83.87% |

### Best KNN Parameters

```python
{
 'n_neighbors': 5,
 'weights': 'uniform'
}
```

---

## 📊 Model Performance

- Logistic Regression Accuracy: **85.48%**
- SVC Accuracy: **85.48%**
- KNN Accuracy: **83.87%**

---

## 💻 Streamlit App

Users can:
- Enter applicant details
- Predict loan approval instantly

---

## ▶️ Run Project

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run Streamlit App

```bash
streamlit run app.py
```

### Run FastAPI

```bash
uvicorn app:app --reload
```

---

## 📦 Files

- app.py
- streamlit.py
- loan.ipynb
- loan_data.csv
- Model.pkl
- Scaler.pkl

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- FastAPI

---

## 👨‍💻 Author

Ram Vilas
