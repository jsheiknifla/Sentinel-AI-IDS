# Sentinel | AI-Powered Intrusion Detection System (IDS) 🛡️

![Version](https://img.shields.io/badge/Version-1.0.4-blueviolet?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg?style=for-the-badge&logo=python)
![Deployment](https://img.shields.io/badge/Deploy-Render-success?style=for-the-badge)

**Sentinel** is an intelligent network security monitoring system that leverages Machine Learning to identify and classify network intrusions in real-time. Built on the NSL-KDD framework, it provides deep visibility into malicious traffic patterns.

## 📈 Model Performance

| Metric | Score |
|--------|------|
| Accuracy | 98.2% |
| Precision | 97.5% |
| Recall | 96.8% |
| F1 Score | 97.1% |

## 🏗️ System Architecture

```text
Packets → Feature Extraction → ML Model → Threat Classification → Dashboard Alerts
```

## 📸 Screenshots

| Dashboard | Real-time Analysis |
|------------|--------------|
| ![Dashboard](static/screenshots/dashboard.png) | ![Analysis](static/screenshots/dashboard.png) |

## 🚀 Key Features

- **Real-time Detection**: Simulated real-time packet analysis and classification.
- **AI-Driven Analytics**: Uses a Random Forest Classifier for high-accuracy threat detection.
- **Premium Dashboard**: A modern, dark-themed UI for monitoring network traffic and alerts.
- **Multi-Class Classification**: Categorizes threats into DoS, Probe, R2L, U2R, and Normal traffic.
- **Data Preprocessing**: Automated handling of categorical encoding and feature scaling.

## 🖥️ Dashboard Features

- Live traffic visualization (Real-time Line Charts)
- Threat alert feed with severity badges
- Packet statistics and total traffic counter
- Attack type distribution analysis
- Threat severity meter (Risk Level percentage)
- Detection history timeline

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Machine Learning**: Scikit-learn, Pandas, NumPy, Joblib
- **Frontend**: HTML5, CSS3 (Vanilla), Chart.js, FontAwesome
- **Dataset**: NSL-KDD (Optimized for multi-class classification)

## 📂 Project Structure

```text
Sentinel-AI-IDS/
├── data/               # Dataset storage
├── models/             # Trained models and scalers
├── static/             # CSS and styling assets
├── templates/          # HTML dashboard
├── app.py              # Main Flask application
├── train_model.py      # ML training pipeline
├── preprocess.py       # Data cleaning & feature engineering
└── requirements.txt    # Project dependencies
```

## ⚙️ Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/yourusername/Sentinel-AI-IDS.git
   cd Sentinel-AI-IDS
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the Model**:
   ```bash
   python train_model.py
   ```

4. **Run the Application**:
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## 📊 Methodology

1. **Data Collection**: Utilizing the NSL-KDD dataset which contains simulated network traffic.
2. **Preprocessing**: Mapping labels into 5 main categories (DoS, Probe, R2L, U2R, Normal) and encoding categorical features.
3. **Training**: Implementing a Random Forest Classifier to learn traffic patterns.
4. **Evaluation**: Measuring performance using Accuracy, Precision, and Recall.
5. **Deployment**: Hosting the model on a Flask server for real-time inference.

---
*Created as a Senior Cybersecurity Portfolio Project.*
