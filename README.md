# 📊 Data Analyst Dashboard (FastAPI + Dash + Yahoo Finance)

An interactive dashboard built with **FastAPI** and **Plotly Dash** that fetches stock data from **Yahoo Finance** and displays it in a line chart.  
This project combines the speed of FastAPI for backend APIs with the flexibility of Dash for visualizations.

---

## 🚀 Features
- ✅ FastAPI backend  
- ✅ Embedded Dash dashboard served at `/dashboard/`  
- ✅ Stock data fetched via [yfinance](https://pypi.org/project/yfinance/)  
- ✅ Interactive Plotly chart of stock closing prices  
- ✅ Bootstrap styling with `dash-bootstrap-components`  

---

## 📂 Project Structure
Data_Analyst_project-python/

│── app.py ------# Main FastAPI + Dash application

│── requirements.txt ------# Python dependencies

│── README.md # Project documentation


## ⚙️ Installation

1. **Clone the repo**
```bash
git clone https://github.com/your-username/data-analyst-dashboard.git
cd data-analyst-dashboard 
```

2. **Create virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate

3. **Running the App**
```
uvicorn app:app --reload
```

🛠️ Requirements

Python 3.9+
FastAPI
Uvicorn
Dash
dash-bootstrap-components
yfinance
pandas

<img width="2406" height="693" alt="image" src="https://github.com/user-attachments/assets/476be77e-df35-4ccb-b5fb-57b84b7bc504" />
