# 🚀 MachineGuardAI – AI-Powered Predictive Maintenance System

## 📌 Project Overview

MachineGuardAI is a Machine Learning-based predictive maintenance system designed to predict potential machine failures using historical machine sensor data.

The project uses a **Random Forest Classifier** to identify machine failure risks and provides an interactive dashboard through Streamlit, along with REST API integration using FastAPI.

The goal is to support proactive maintenance, reduce unexpected machine downtime, and improve industrial operational efficiency.

## 🎯 Objectives

- Predict potential machine failures using Machine Learning.
- Analyze machine sensor data to identify failure patterns.
- Provide real-time prediction through REST APIs.
- Display prediction results using an interactive dashboard.
- Support data-driven predictive maintenance decisions.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest | Failure prediction model |
| FastAPI | Backend REST API |
| Streamlit | Interactive dashboard |
| SQLite | Database (if configured) |

## ⚙️ Key Features

- **Data Preprocessing:** Cleaning and preparing machine sensor data.
- **Machine Learning:** Random Forest classification for machine failure prediction.
- **Failure Detection:** Identifying normal and potential failure conditions.
- **REST API:** FastAPI-based prediction endpoints.
- **Interactive Dashboard:** Streamlit interface for displaying predictions.
- **Model Persistence:** Saving trained ML components for reuse.

## 📊 Dataset Information

The project uses machine sensor data containing features such as:

- Machine Type
- Air Temperature
- Process Temperature
- Rotational Speed
- Torque
- Tool Wear

The dataset is used to train and evaluate the machine failure prediction model.

## 🧠 Machine Learning Workflow

1. Data Collection
2. Exploratory Data Analysis (EDA)
3. Data Cleaning and Preprocessing
4. Feature Engineering
5. Model Training using Random Forest
6. Model Evaluation
7. Model Integration with FastAPI
8. Interactive Dashboard using Streamlit

## 🏗️ Project Architecture

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/ab70c063-49e5-43b7-accd-0f3af72e26e5" />


## 🚀 Installation & Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MachineGuardAI
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

**Start FastAPI backend**

```bash
#uvicorn app.main:app --reload
```

**Open API documentation**

```text
http://127.0.0.1:8000/docs
```

**Start Streamlit dashboard**

```bash
#streamlit run dashboard/app.py
```



## 🔮 Future Enhancements

- Integrate Deep Learning models for advanced failure prediction.
- Add real-time IoT sensor data integration.
- Implement predictive maintenance analytics.
- Deploy the application on a cloud platform.
- Add monitoring and historical prediction reports.

## 👩‍💻 Author

**Mayuri Shete Vivek**

Aspiring AI / Machine Learning Engineer

- GitHub: https://github.com/mayurishete001
- LinkedIn: https://www.linkedin.com/in/mayuri-shete-69750a2a9

---

⭐ If you find this project interesting, feel free to star the repository!
