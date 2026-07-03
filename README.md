# 🌿 Plant Disease Risk Prediction using Machine Learning

A Machine Learning-based web application that predicts the **Plant Disease Risk Level** using agricultural and environmental parameters. The model is trained using the **LightGBM** algorithm and deployed through a **Flask** web application with an interactive HTML/CSS interface.

---

## 📌 Project Overview

This project predicts the **risk level of plant disease** based on user-provided agricultural data such as crop type, season, temperature, humidity, rainfall, soil properties, and other environmental factors.

The application uses a trained **LightGBM Classifier** to generate predictions and provides a simple web interface where users can enter the required inputs.

---

## 🚀 Features

- End-to-End Machine Learning Pipeline
- Data Preprocessing and Feature Engineering
- Exploratory Data Analysis (EDA)
- Label Encoding of Categorical Features
- Hyperparameter Tuning
- LightGBM Classification Model
- Model Serialization using Pickle & Joblib
- Flask-based Web Application
- Responsive HTML & CSS User Interface
- Real-Time Disease Risk Prediction

---

## 🛠️ Technologies Used

### Programming Language

- Python 

### Machine Learning

- Pandas
- NumPy
- Scikit-learn
- LightGBM

### Web Development

- Flask
- HTML5
- CSS3

### Model Serialization

- Pickle
- Joblib

---

## 📂 Project Structure

```
Plant Disease Detection ML/
│
├── app.py
│
├── dataset/
│
├── models/
│   ├── plant_disease_model.pkl
│   ├── label_encoders.pkl
│   ├── target_encoder.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── Plant_Disease_Prediction.ipynb
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── style.css
│
├── requirements.txt
│
└── README.md
```

---

## ⚙️ Machine Learning Workflow

```
Dataset
        ↓
Data Preprocessing
        ↓
Exploratory Data Analysis
        ↓
Feature Engineering
        ↓
Label Encoding
        ↓
Train-Test Split
        ↓
Model Training
        ↓
Hyperparameter Tuning
        ↓
Model Evaluation
        ↓
Model Serialization (.pkl)
        ↓
Flask Deployment
        ↓
Web Prediction
```

---

## 📊 Input Features

The model uses the following features:

- Record ID
- Crop Type
- Season
- Temperature (°C)
- Humidity (%)
- Rainfall (mm)
- Soil Moisture (%)
- Leaf Wetness Hours
- Wind Speed (km/h)
- Soil pH
- Nitrogen Level
- Previous Disease History
- Days Since Planting
- Disease Occurred
- Disease Type

---

## 🎯 Output

The model predicts the **Plant Disease Risk Level**.

Example:

```
Prediction:

Disease Risk Level

HIGH
```

---

## ▶️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/plant-disease-risk-prediction.git
```

Move into the project folder.

```bash
cd "Plant Disease Detection ML"
```

---

### Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

Command Prompt

```cmd
.venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🖥️ Application Workflow

1. Open the web application.
2. Enter agricultural and environmental parameters.
3. Click **Predict Disease Risk**.
4. The Flask backend processes the input.
5. The trained LightGBM model predicts the disease risk.
6. The result is displayed on the webpage.

---

## 📈 Machine Learning Model

Algorithm Used:

- LightGBM Classifier

The model was selected after preprocessing, training, evaluation, and hyperparameter tuning.

---

## 💡 Future Improvements

- Train using real agricultural datasets.
- Remove non-essential input features.
- Integrate live weather APIs.
- Develop a mobile application.
- Deploy the application to Render, Railway, or AWS.
- Add image-based disease detection using Deep Learning (CNN).


## 👨‍💻 Author

**Prasanna Rajan**

Electronics and Communication Engineering (ECE)

Machine Learning Enthusiast

---

## 📜 License

This project is developed for educational and learning purposes.