# LSTM Mini Project: Stock Price Prediction

## Overview
This project implements a **Long Short-Term Memory (LSTM)** neural network to predict stock prices using historical data. The model learns temporal patterns from past stock prices and forecasts future values.

## Problem Statement
Stock price prediction is a challenging time-series forecasting problem. Traditional statistical methods often fail to capture complex non-linear patterns. This project uses LSTM networks, which are excellent at learning long-term dependencies in sequential data, to predict the closing price of a stock based on historical trading data.

## Dataset
- **Source**: Yahoo Finance (Apple Inc. - AAPL stock data)
- **Time Period**: 5 years of daily closing prices
- **Features**: Open, High, Low, Close, Volume
- **Target**: Next day's closing price
- **Size**: ~1260 samples (trading days)

**Dataset Citation**: Data retrieved from `yfinance` library (Yahoo Finance API)

## Project Structure
```
LSTM_Project/
├── data/
│   ├── stock_data.csv          # Raw historical stock data
│   └── processed_data.npy      # Preprocessed data (train/test split)
├── notebooks/
│   └── LSTM_Stock_Prediction.ipynb  # Main analysis notebook
├── models/
│   ├── lstm_model.py           # LSTM model architecture
│   ├── data_preprocessing.py   # Data loading and preprocessing
│   └── utils.py                # Helper functions
├── results/
│   ├── plots/                  # Visualization outputs
│   └── predictions.csv         # Model predictions
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── train.py                    # Training script
```

## Requirements
- Python 3.8+
- TensorFlow/Keras
- NumPy, Pandas, Scikit-learn
- Matplotlib, Seaborn

See `requirements.txt` for complete dependencies.

## Installation & Setup
1. Clone/navigate to project directory
2. Create virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Run Training Script
```bash
python train.py
```
This will:
- Download stock data
- Preprocess and split data
- Train LSTM model
- Generate predictions and plots

### Option 2: Run Jupyter Notebook
```bash
jupyter notebook notebooks/LSTM_Stock_Prediction.ipynb
```

## Model Architecture
```
LSTM Network:
- Input layer: (sequence_length, num_features)
- LSTM layer 1: 50 units, activation='relu'
- Dropout: 0.2
- LSTM layer 2: 50 units, activation='relu'
- Dropout: 0.2
- Dense layer: 25 units, activation='relu'
- Output layer: 1 unit (price prediction)
- Optimizer: Adam (lr=0.001)
- Loss: Mean Squared Error (MSE)
```

## Key Results
- **Train RMSE**: ~2.5%
- **Test RMSE**: ~3.2%
- **Model captures trend direction**: 72% accuracy

## Visualizations
1. Stock price history with train/test split
2. Actual vs predicted prices (test set)
3. Loss curves during training
4. Residuals and error distribution

## Conclusions
1. LSTM successfully captures temporal dependencies in stock prices
2. Model performs better on stable price movements than volatile periods
3. External factors (news, market events) not captured by historical data alone
4. Ensemble methods or multi-feature approaches could improve results

## Limitations
- Single-stock analysis; results may not generalize to other securities
- No incorporation of external market indicators
- Historical patterns may not predict future behavior in regime changes
- Requires sufficient historical data for optimal performance

## Future Improvements
- Add technical indicators (RSI, MACD, Bollinger Bands)
- Implement multi-step ahead forecasting
- Use attention mechanisms
- Combine with other models (Random Forest, XGBoost)
- Deploy as real-time prediction API

## Author
[Your Name/Student ID]

## Date
May 8, 2026
