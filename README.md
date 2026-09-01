# 🌧️ AI-Based Early Warning & Landslide Risk Monitoring System

## SIH2026 — SIH26001

An AI-assisted real-time landslide risk monitoring prototype designed to assess landslide risk using **environmental parameters** and provide an immediate risk assessment.

This is the **Version 1 prototype** developed for the internal evaluation round.

---

## 🎯 Objective

Landslides in the North Eastern Region (NER) can be triggered or intensified by environmental conditions such as heavy rainfall and increased soil moisture.

The objective of this prototype is to:

* Monitor environmental parameters in real time
* Analyze the collected parameters
* Assess the current level of landslide risk
* Provide a simple and understandable risk indication
* Demonstrate the foundation of an early-warning system

---

## 🚀 Current Version — V1

The current prototype focuses on **environmental parameters and real-time risk assessment**.

### Current Features

* 🌧️ Rainfall monitoring
* 💧 Soil moisture monitoring
* 🌡️ Temperature monitoring
* 💦 Humidity monitoring
* 📊 Real-time parameter visualization
* ⚠️ Risk assessment based on environmental conditions
* 🟢 Low / 🟡 Moderate / 🟠 High / 🔴 Critical risk levels
* 📈 Risk score generation
* 💻 Web-based monitoring dashboard

> **Note:** GIS/maps, location-specific prediction, historical-data analysis and advanced ML-based prediction are planned for future versions.

---

## 🏗️ System Architecture

```text
Environmental Parameters
          ↓
    Data Processing
          ↓
   Risk Assessment
          ↓
    Risk Score
          ↓
   Risk Classification
          ↓
   Web Dashboard
          ↓
     Early Warning
```

---

## 📁 Project Structure

```text
landslide-risk-monitor/
│
├── app.py
├── risk_model.py
│
├── templates/
│   └── index.html
│
├── requirements.txt
├── README.md
└── .gitignore
```

### File Description

| File                   | Purpose                               |
| ---------------------- | ------------------------------------- |
| `app.py`               | Flask application and backend logic   |
| `risk_model.py`        | Risk assessment and calculation logic |
| `templates/index.html` | Frontend monitoring dashboard         |
| `requirements.txt`     | Python dependencies                   |
| `README.md`            | Project documentation                 |

---

## ⚙️ Technologies Used

### Backend

* Python
* Flask

### Frontend

* HTML
* CSS
* JavaScript

### Data & Risk Assessment

* Environmental parameters
* Rule/threshold-based risk assessment
* Real-time parameter processing

---

## 🖥️ Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/landslide-risk-monitor.git
cd landslide-risk-monitor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open the dashboard

Open the local URL shown in the terminal, typically:

```text
http://127.0.0.1:5000
```

---

## 📊 Risk Assessment

The prototype evaluates environmental conditions and converts them into an understandable risk level.

Example:

```text
Environmental Conditions
        ↓
Parameter Analysis
        ↓
Risk Score
        ↓
┌──────────────────────┐
│      LOW RISK        │
│   MODERATE RISK      │
│      HIGH RISK       │
│    CRITICAL RISK     │
└──────────────────────┘
```

The thresholds and assessment logic can be improved as more reliable historical and field data becomes available.

---

## 🔮 Future Development

### V2 — Data & Prediction

* Historical environmental datasets
* Improved statistical analysis
* Machine learning-based prediction
* Model evaluation and validation
* More environmental parameters

### V3 — Spatial Intelligence

* GIS/map integration
* Location-specific risk assessment
* High-risk zone visualization
* Spatial environmental data

### V4 — Complete Early Warning System

* Real-time sensor integration
* Location-specific alerts
* Automated warnings
* Historical trend analysis
* Regional risk monitoring
* Improved prediction accuracy

---

## 🌏 Target Application

The system is intended as a foundation for landslide risk monitoring in the **North Eastern Region of India**, where environmental conditions and terrain can contribute to landslide hazards.

The long-term goal is to develop a system capable of combining **real-time environmental data, historical information, spatial analysis and predictive models** to support early warning and disaster-risk reduction.

---

## 👥 Project

**Smart India Hackathon 2026**

**Problem Statement:** SIH26001
**Theme:** AI-Based Early Warning & Landslide Risk Monitoring System in NER

---

## ⚠️ Disclaimer

This repository contains a prototype developed for demonstration and evaluation purposes. The current risk assessment should not be considered an operational disaster-warning system. Further validation using reliable historical, geographical and field data is required before real-world deployment.
