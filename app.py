from fastapi import FastAPI
from fastapi.middleware.wsgi import WSGIMiddleware
import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import yfinance as yf
import pandas as pd

# ------------------------------
# 1️⃣ FastAPI app
# ------------------------------
app = FastAPI(title="Data Analyst Dashboard API")

# ------------------------------
# 2️⃣ Fetch stock data
# ------------------------------
ticker = "AAPL"
try:
    data = yf.download(ticker, period="6mo", auto_adjust=True)
    data.reset_index(inplace=True)
    print(data.head())
except Exception as e:
    print("Error fetching data:", e)
    data = pd.DataFrame({"Date": [], "Close": []})

# ------------------------------
# 3️⃣ Dash app
# ------------------------------
dash_app = dash.Dash(
    __name__,
    requests_pathname_prefix="/dashboard/",
    external_stylesheets=[dbc.themes.BOOTSTRAP]
)

if not data.empty:
    if ("Close", ticker) in data.columns:
        close_col = data[("Close", ticker)]
    elif "Close" in data.columns:
        close_col = data["Close"]
    else:
        close_col = []

    fig_data = [{
        "x": data["Date"],
        "y": close_col,
        "type": "line",
        "name": ticker
    }]
else:
    fig_data = []

dash_app.layout = html.Div([
    html.H1("Data Analyst Dashboard"),
    dcc.Graph(
        id="stock-chart",
        figure={
            "data": fig_data,
            "layout": {"title": f"{ticker} Stock Price (Last 6 Months)"}
        }
    )
])

# ------------------------------
# 4️⃣ Mount Dash to FastAPI
# ------------------------------
app.mount("/dashboard/", WSGIMiddleware(dash_app.server))

# ------------------------------
# 5️⃣ FastAPI root route
# ------------------------------
@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI + Dash project!"}
