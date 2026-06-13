# Stock Price Trend Prediction with LSTM
# AI/ML Internership Project
# Author: Intern

"""
INTRODUCTION:
This project predicts future stock prices using Long Short-Term Memory (LSTM) neural networks.
It fetches real stock data from Yahoo Finance, preprocesses it, trains an LSTM model,
and visualizes predictions against actual prices. Moving Average and RSI indicators
are integrated for enhanced technical analysis.

ABSTRACT:
An LSTM-based stock price prediction system that uses historical OHLCV data to forecast
future closing prices. The model is trained on 5 years of Apple (AAPL) stock data and
achieves competitive accuracy. Integrated with technical indicators (SMA, EMA, RSI)
for comprehensive analysis.

TOOLS USED:
- Python 3.13
- TensorFlow / Keras - LSTM model
- Pandas - data manipulation
- NumPy - numerical operations
- Matplotlib - visualization
- yfinance - Yahoo Finance API for stock data
- scikit-learn - data preprocessing (MinMaxScaler)

STEPS INVOLVED:
1. Fetch historical stock data using yfinance
2. Calculate technical indicators (SMA, EMA, RSI)
3. Normalize data using MinMaxScaler
4. Prepare sequences for LSTM input
5. Build and train LSTM model
6. Evaluate and visualize predictions
7. Plot comprehensive analysis charts

CONCLUSION:
This project demonstrates time series forecasting with deep learning. The LSTM model
captures temporal patterns in stock data and provides reasonable short-term predictions.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler
from tensorflow import keras
from tensorflow.keras import layers
import logging
import warnings

warnings.filterwarnings('ignore')
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ---- Configuration ----
TICKER = "AAPL"
START_DATE = "2019-01-01"
END_DATE = "2024-01-01"
SEQUENCE_LENGTH = 60  # Number of past days to use for prediction
EPOCHS = 50
BATCH_SIZE = 32
MODEL_PATH = f"lstm_stock_{TICKER.lower()}.keras"
PREDICTION_DAYS = 30  # Days to predict into the future


def fetch_stock_data(ticker=TICKER, start=START_DATE, end=END_DATE):
    """Fetch historical stock data from Yahoo Finance."""
    logger.info(f"Fetching {ticker} stock data from {start} to {end}")
    df = yf.download(ticker, start=start, end=end, progress=False)
    logger.info(f"Fetched {len(df)} rows of data")
    logger.info(f"Date range: {df.index[0].date()} to {df.index[-1].date()}")
    return df


def add_technical_indicators(df):
    """
    Add technical indicators to the dataframe:
    - SMA_20: 20-day Simple Moving Average
    - SMA_50: 50-day Simple Moving Average
    - EMA_20: 20-day Exponential Moving Average
    - RSI: Relative Strength Index (14-day)
    """
    # Simple Moving Averages
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    df['SMA_50'] = df['Close'].rolling(window=50).mean()

    # Exponential Moving Average
    df['EMA_20'] = df['Close'].ewm(span=20, adjust=False).mean()

    # RSI (Relative Strength Index)
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))

    # Drop NaN rows from indicator calculations
    df.dropna(inplace=True)
    logger.info(f"Technical indicators added. Data shape: {df.shape}")
    return df


def prepare_data(df, feature_columns=None, target_column='Close'):
    """
    Prepare data for LSTM training.
    Normalize features and create sequences.
    """
    if feature_columns is None:
        feature_columns = ['Close', 'Volume', 'SMA_20', 'SMA_50', 'RSI']

    data = df[feature_columns].values
    target_idx = feature_columns.index(target_column)

    # Scale data
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(data)

    # Create sequences
    X, y = [], []
    for i in range(SEQUENCE_LENGTH, len(scaled_data)):
        X.append(scaled_data[i - SEQUENCE_LENGTH:i])
        y.append(scaled_data[i, target_idx])  # Predict Close price

    X = np.array(X)
    y = np.array(y)

    # Split: 80% train, 20% test
    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    logger.info(f"Training samples: {len(X_train)}, Test samples: {len(X_test)}")
    logger.info(f"Feature shape: {X.shape}, Target shape: {y.shape}")
    logger.info(f"Features used: {feature_columns}")

    return X_train, X_test, y_train, y_test, scaler, target_idx, feature_columns


def build_lstm_model(input_shape):
    """
    Build LSTM model for stock price prediction.
    Architecture: LSTM -> Dropout -> LSTM -> Dropout -> Dense -> Output
    """
    model = keras.Sequential([
        layers.LSTM(128, return_sequences=True, input_shape=input_shape),
        layers.Dropout(0.2),

        layers.LSTM(64, return_sequences=True),
        layers.Dropout(0.2),

        layers.LSTM(32, return_sequences=False),
        layers.Dropout(0.2),

        layers.Dense(64, activation='relu'),
        layers.Dropout(0.1),
        layers.Dense(32, activation='relu'),
        layers.Dense(1)
    ])

    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='mean_squared_error',
        metrics=['mae']
    )

    logger.info("LSTM model built")
    model.summary(print_fn=logger.info)
    return model


def train_model(model, X_train, y_train, X_test, y_test):
    """Train the LSTM model."""
    callbacks = [
        keras.callbacks.EarlyStopping(
            patience=10, restore_best_weights=True, monitor='val_loss'
        ),
        keras.callbacks.ReduceLROnPlateau(
            factor=0.5, patience=5, min_lr=1e-6
        ),
    ]

    history = model.fit(
        X_train, y_train,
        validation_data=(X_test, y_test),
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        callbacks=callbacks,
        verbose=1
    )

    return history


def plot_results(history, y_test_actual, y_pred_actual, df, split_idx):
    """Create comprehensive visualization of results."""
    fig, axes = plt.subplots(3, 2, figsize=(18, 14))
    fig.suptitle(f'{TICKER} Stock Price Prediction with LSTM', fontsize=16, fontweight='bold')

    # 1. Training History - Loss
    axes[0, 0].plot(history.history['loss'], label='Train Loss', linewidth=2)
    axes[0, 0].plot(history.history['val_loss'], label='Val Loss', linewidth=2)
    axes[0, 0].set_title('Model Training Loss')
    axes[0, 0].set_xlabel('Epoch')
    axes[0, 0].set_ylabel('Loss (MSE)')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    # 2. Training History - MAE
    axes[0, 1].plot(history.history['mae'], label='Train MAE', linewidth=2)
    axes[0, 1].plot(history.history['val_mae'], label='Val MAE', linewidth=2)
    axes[0, 1].set_title('Model Training MAE')
    axes[0, 1].set_xlabel('Epoch')
    axes[0, 1].set_ylabel('MAE')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)

    # 3. Actual vs Predicted (Test Set)
    test_dates = df.index[split_idx + SEQUENCE_LENGTH:]
    axes[1, 0].plot(test_dates, y_test_actual, label='Actual', linewidth=2, color='blue')
    axes[1, 0].plot(test_dates, y_pred_actual, label='Predicted', linewidth=2, color='red', alpha=0.8)
    axes[1, 0].set_title('Actual vs Predicted Stock Price (Test Set)')
    axes[1, 0].set_xlabel('Date')
    axes[1, 0].set_ylabel('Price ($)')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)

    # 4. Prediction Error Distribution
    errors = y_test_actual - y_pred_actual
    axes[1, 1].hist(errors, bins=50, edgecolor='black', alpha=0.7)
    axes[1, 1].axvline(x=0, color='red', linestyle='--')
    axes[1, 1].set_title(f'Prediction Error Distribution\nMean: ${errors.mean():.2f}, Std: ${errors.std():.2f}')
    axes[1, 1].set_xlabel('Error ($)')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].grid(True, alpha=0.3)

    # 5. Full Price History with Indicators
    axes[2, 0].plot(df.index, df['Close'], label='Close', linewidth=1.5, color='black')
    axes[2, 0].plot(df.index, df['SMA_20'], label='SMA 20', linewidth=1, alpha=0.8)
    axes[2, 0].plot(df.index, df['SMA_50'], label='SMA 50', linewidth=1, alpha=0.8)
    axes[2, 0].plot(df.index, df['EMA_20'], label='EMA 20', linewidth=1, alpha=0.8)
    axes[2, 0].set_title('Stock Price with Moving Averages')
    axes[2, 0].set_xlabel('Date')
    axes[2, 0].set_ylabel('Price ($)')
    axes[2, 0].legend(fontsize=8)
    axes[2, 0].grid(True, alpha=0.3)

    # 6. RSI
    axes[2, 1].plot(df.index, df['RSI'], linewidth=1, color='purple')
    axes[2, 1].axhline(y=70, color='red', linestyle='--', label='Overbought (70)')
    axes[2, 1].axhline(y=30, color='green', linestyle='--', label='Oversold (30)')
    axes[2, 1].fill_between(df.index, 30, 70, alpha=0.1, color='gray')
    axes[2, 1].set_title('Relative Strength Index (RSI)')
    axes[2, 1].set_xlabel('Date')
    axes[2, 1].set_ylabel('RSI')
    axes[2, 1].legend(fontsize=8)
    axes[2, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('stock_prediction_results.png', dpi=150, bbox_inches='tight')
    plt.close()
    logger.info("Results plot saved to stock_prediction_results.png")


def main():
    """Main pipeline: fetch data, prepare, train, evaluate, plot."""
    # Step 1: Fetch data
    df = fetch_stock_data()

    # Step 2: Add technical indicators
    df = add_technical_indicators(df)

    # Step 3: Prepare data for LSTM
    X_train, X_test, y_train, y_test, scaler, target_idx, features = prepare_data(df)

    # Step 4: Build model
    model = build_lstm_model(input_shape=(X_train.shape[1], X_train.shape[2]))

    # Step 5: Train
    history = train_model(model, X_train, y_train, X_test, y_test)

    # Step 6: Predict
    y_pred_scaled = model.predict(X_test, verbose=0)

    # Inverse transform to get actual prices
    # Create dummy arrays for inverse transform
    y_test_extended = np.zeros((len(y_test), len(features)))
    y_test_extended[:, target_idx] = y_test
    y_test_actual = scaler.inverse_transform(y_test_extended)[:, target_idx]

    y_pred_extended = np.zeros((len(y_pred_scaled), len(features)))
    y_pred_extended[:, target_idx] = y_pred_scaled.flatten()
    y_pred_actual = scaler.inverse_transform(y_pred_extended)[:, target_idx]

    # Step 7: Calculate metrics
    mse = np.mean((y_test_actual - y_pred_actual) ** 2)
    rmse = np.sqrt(mse)
    mae = np.mean(np.abs(y_test_actual - y_pred_actual))
    mape = np.mean(np.abs((y_test_actual - y_pred_actual) / y_test_actual)) * 100

    logger.info("=" * 50)
    logger.info("EVALUATION METRICS:")
    logger.info(f"  RMSE: ${rmse:.2f}")
    logger.info(f"  MAE:  ${mae:.2f}")
    logger.info(f"  MAPE: {mape:.2f}%")
    logger.info("=" * 50)

    # Step 8: Plot results
    split_idx = len(X_train)
    plot_results(history, y_test_actual, y_pred_actual, df, split_idx)

    # Step 9: Save model
    model.save(MODEL_PATH)
    logger.info(f"Model saved to {MODEL_PATH}")

    # Step 10: Predict next N days
    last_sequence = scaler.transform(df[features].values[-SEQUENCE_LENGTH:])
    predictions = []
    current_sequence = last_sequence.copy()

    for _ in range(PREDICTION_DAYS):
        pred_input = current_sequence.reshape(1, SEQUENCE_LENGTH, len(features))
        next_pred = model.predict(pred_input, verbose=0)[0][0]
        
        # Create full feature row (use last known values for other features)
        new_row = current_sequence[-1].copy()
        new_row[target_idx] = next_pred
        current_sequence = np.vstack([current_sequence[1:], new_row])
        predictions.append(next_pred)

    # Inverse transform predictions
    pred_extended = np.zeros((len(predictions), len(features)))
    pred_extended[:, target_idx] = predictions
    future_prices = scaler.inverse_transform(pred_extended)[:, target_idx]

    logger.info(f"\nNext {PREDICTION_DAYS} days predicted prices:")
    for i, price in enumerate(future_prices):
        logger.info(f"  Day {i+1}: ${price:.2f}")

    return model, history, y_test_actual, y_pred_actual


if __name__ == "__main__":
    main()
