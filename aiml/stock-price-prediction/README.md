# Stock Price Trend Prediction with LSTM

## Introduction
A time series forecasting system that predicts stock prices using Long Short-Term Memory (LSTM) neural networks. Fetches real data from Yahoo Finance and provides comprehensive technical analysis.

## Abstract
This project uses a 3-layer LSTM network trained on 5 years of AAPL stock data to predict future closing prices. Integrated with technical indicators including SMA (20/50), EMA (20), and RSI for enhanced analysis. Achieves competitive accuracy with RMSE evaluation.

## Tools Used
- Python 3.13
- TensorFlow 2.21 / Keras 3.14
- Pandas, NumPy, Matplotlib
- yfinance 1.4
- scikit-learn (MinMaxScaler)

## Steps Involved in Building
1. Fetched historical AAPL data via yfinance API
2. Calculated technical indicators: SMA, EMA, RSI
3. Normalized data with MinMaxScaler
4. Created 60-day sequences for LSTM input
5. Built 3-layer LSTM with dropout (128->64->32 units)
6. Trained with early stopping and learning rate scheduling
7. Evaluated with RMSE, MAE, MAPE metrics
8. Generated comprehensive visualization plots
9. Implemented future price prediction

## Conclusion
The LSTM model successfully captures temporal patterns in stock data. Integrated technical indicators provide additional context for trading decisions.

## How to Run
```bash
pip install -r requirements.txt
python stock_predictor.py
```

## Project Structure
```
stock-price-prediction/
├── stock_predictor.py    # Main prediction script
├── requirements.txt      # Dependencies
└── README.md            # This file
```
