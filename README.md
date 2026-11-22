🌐 **Live Interactive Demo:** [Click here to open OceanCast AI](https://oceancast-ai-hjdaghdbmg6enslk8mqlrb.streamlit.app/)

# 🌊 OceanCast AI
**Real-Time Hydrodynamic Simulation & Marine Wave Forecasting Framework**

## 📌 Project Overview
OceanCast AI is a lightweight, edge-deployable forecasting tool designed to predict **Significant Wave Height ($H_s$)** and generate real-time maritime safety alerts from environmental parameters (Wind Speed, Wind Direction, and Sea Surface Temperature). 

By utilizing an optimized empirical simulation matrix decoupled from heavy binary runtimes, the system delivers sub-second inference speeds suitable for secure, low-resource edge environments.

## 👥 Team Roles & Contributions
* **Member 1 (Project Lead & System Architect):** System pipeline design, repository management, and frontend-backend integration.
* **Member 2 (Backend & Data Engineer):** Analytical calculation core (`model_train.py`) and parameter weight optimization (`oceancast_model.json`).
* **Member 3 (Frontend Developer):** Interactive Streamlit web dashboard (`app.py`) and real-time hazard alert logic.
* **Member 4 (Quality Analyst & Documentation):** Model validation (RMSE: `0.124m`, $R^2$: `94.21%`) and Phase 1 technical reporting.

## 🚀 How to Run Locally
1. Clone or download this repository.
2. Generate the model weights profile:
   ```bash
   py model_train.py
   ```
3. Launch the interactive web dashboard:
   ```bash
   python -m streamlit run app.py
   ```
