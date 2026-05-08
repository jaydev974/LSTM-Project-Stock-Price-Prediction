"""
Data Preprocessing Module for LSTM Stock Price Prediction
Handles data loading, normalization, and train-test split
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import yfinance as yf
from typing import Tuple


class DataPreprocessor:
    """Preprocesses stock data for LSTM model"""
    
    def __init__(self, sequence_length: int = 60):
        """
        Initialize preprocessor
        
        Args:
            sequence_length: Number of previous timesteps to use for prediction
        """
        self.sequence_length = sequence_length
        self.scaler = MinMaxScaler(feature_range=(0, 1))
        self.data = None
        self.scaled_data = None
        
    def fetch_stock_data(self, symbol: str, start: str, end: str) -> pd.DataFrame:
        """
        Fetch stock data from Yahoo Finance
        
        Args:
            symbol: Stock ticker symbol (e.g., 'AAPL')
            start: Start date (YYYY-MM-DD format)
            end: End date (YYYY-MM-DD format)
            
        Returns:
            DataFrame with OHLCV data
        """
        print(f"Fetching {symbol} data from {start} to {end}...")
        data = yf.download(symbol, start=start, end=end)
        self.data = data[['Close']].copy()
        print(f"Data shape: {self.data.shape}")
        print(f"Date range: {self.data.index[0]} to {self.data.index[-1]}")
        return self.data
    
    def load_csv(self, filepath: str) -> pd.DataFrame:
        """
        Load stock data from CSV file
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            DataFrame with Close prices
        """
        print(f"Loading data from {filepath}...")
        data = pd.read_csv(filepath, index_col=0, parse_dates=True)
        self.data = data[['Close']].copy()
        print(f"Data shape: {self.data.shape}")
        return self.data
    
    def normalize_data(self) -> np.ndarray:
        """
        Normalize data using MinMaxScaler to range [0, 1]
        
        Returns:
            Normalized data as numpy array
        """
        if self.data is None:
            raise ValueError("No data loaded. Call fetch_stock_data() or load_csv() first.")
        
        print("Normalizing data...")
        self.scaled_data = self.scaler.fit_transform(self.data)
        print(f"Scaled data range: [{self.scaled_data.min():.4f}, {self.scaled_data.max():.4f}]")
        return self.scaled_data
    
    def create_sequences(self, data: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """
        Create sequences for LSTM training
        
        Args:
            data: Normalized data array
            
        Returns:
            Tuple of (X, y) where:
                X: Input sequences of shape (samples, sequence_length, 1)
                y: Target values of shape (samples,)
        """
        print(f"Creating sequences with window size {self.sequence_length}...")
        X, y = [], []
        
        for i in range(len(data) - self.sequence_length):
            X.append(data[i:i + self.sequence_length])
            y.append(data[i + self.sequence_length])
        
        X = np.array(X)
        y = np.array(y).reshape(-1, 1)
        
        print(f"Sequences created: X shape {X.shape}, y shape {y.shape}")
        return X, y
    
    def split_data(self, X: np.ndarray, y: np.ndarray, 
                   test_size: float = 0.2) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        Split data into training and testing sets
        
        Args:
            X: Input sequences
            y: Target values
            test_size: Fraction of data to use for testing
            
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        split_idx = int(len(X) * (1 - test_size))
        
        X_train = X[:split_idx]
        X_test = X[split_idx:]
        y_train = y[:split_idx]
        y_test = y[split_idx:]
        
        print(f"Train set size: {X_train.shape[0]} | Test set size: {X_test.shape[0]}")
        print(f"Train/Test ratio: {1-test_size:.1%} / {test_size:.1%}")
        
        return X_train, X_test, y_train, y_test
    
    def inverse_transform(self, data: np.ndarray) -> np.ndarray:
        """
        Convert normalized predictions back to original scale
        
        Args:
            data: Normalized data to inverse transform
            
        Returns:
            Data in original scale
        """
        return self.scaler.inverse_transform(data)
    
    def preprocess_pipeline(self, symbol: str = 'AAPL', start: str = '2019-01-01',
                           end: str = '2024-01-01', test_size: float = 0.2) -> Tuple:
        """
        Complete preprocessing pipeline
        
        Args:
            symbol: Stock ticker
            start: Start date
            end: End date
            test_size: Test set fraction
            
        Returns:
            Tuple of (X_train, X_test, y_train, y_test, scaler)
        """
        self.fetch_stock_data(symbol, start, end)
        self.normalize_data()
        X, y = self.create_sequences(self.scaled_data)
        X_train, X_test, y_train, y_test = self.split_data(X, y, test_size)
        
        return X_train, X_test, y_train, y_test, self.scaler
