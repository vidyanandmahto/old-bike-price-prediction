# 🚲 Bike Price Prediction Using Machine Learning

A Machine Learning web application that predicts the price of a used bike based on various features such as brand, owner type, age, engine power, and kilometers driven.

The project includes the complete machine learning pipeline—from data preprocessing and model training to deployment using Flask.

---

## 📌 Features

- Predicts used bike prices instantly
- User-friendly Flask web interface
- Random Forest Regression model
- Data preprocessing and feature engineering
- Interactive HTML templates
- Easy to customize and extend

---

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- Joblib
- HTML
- CSS

---

## 📂 Project Structure

```
bike-price-prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── Model/
│   └── bike_price_model.lb
│
├── Data/
│   └── Used_Bikes.csv
│
├── Notebook/
│   └── bike_price_prediction.ipynb
│
├── templates/
│   ├── index.html
│   ├── project.html
│   ├── about.html
│   ├── contact.html
│   └── history.html
│
└── static/
    ├── css/
    └── images/
```

---

## 📊 Dataset

The dataset contains information about used motorcycles, including:

- Brand
- Owner Type
- Age
- Kilometers Driven
- Engine Power
- Selling Price

---

## 🤖 Machine Learning Workflow

- Data Cleaning
- Duplicate Removal
- Feature Encoding
- Exploratory Data Analysis (EDA)
- Train-Test Split
- Model Training
- Model Evaluation
- Model Deployment

---

## 🧠 Model Used

Random Forest Regressor

Performance Metrics:

- R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/bike-price-prediction.git
```

Move into the project folder

```bash
cd bike-price-prediction
```

Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run the Flask App

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000/
```

---

## 📷 Application Preview

The application allows users to enter:

- Bike Brand
- Owner Type
- Bike Age
- Engine Power
- Kilometers Driven

and predicts the estimated selling price instantly.

---

## 🔮 Future Improvements

- Better UI Design
- Model Comparison
- Hyperparameter Tuning
- Deployment on Render
- User Authentication
- Prediction History
- API Integration

---

## 👨‍💻 Author

Vidyanand Mahto

---

## 📜 License

This project is licensed under the MIT License.