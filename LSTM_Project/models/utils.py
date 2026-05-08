"""
Utility functions for LSTM Stock Price Prediction
Metrics calculation, visualization, and evaluation tools
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
from typing import Tuple


class MetricsCalculator:
    """Calculate various performance metrics"""
    
    @staticmethod
    def calculate_rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Root Mean Squared Error"""
        return np.sqrt(mean_squared_error(y_true, y_pred))
    
    @staticmethod
    def calculate_mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Mean Absolute Error"""
        return mean_absolute_error(y_true, y_pred)
    
    @staticmethod
    def calculate_mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Mean Absolute Percentage Error"""
        return mean_absolute_percentage_error(y_true, y_pred)
    
    @staticmethod
    def calculate_direction_accuracy(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate percentage of correct direction predictions
        (whether price goes up or down)
        """
        y_true = y_true.flatten()
        y_pred = y_pred.flatten()
        
        if len(y_true) < 2:
            return 0.0
        
        true_diff = np.diff(y_true)
        pred_diff = np.diff(y_pred)
        
        correct = np.sum((true_diff > 0) == (pred_diff > 0))
        accuracy = (correct / len(true_diff)) * 100
        return accuracy
    
    @staticmethod
    def print_metrics(y_true: np.ndarray, y_pred: np.ndarray, set_name: str = "Test"):
        """
        Print comprehensive metrics
        
        Args:
            y_true: True values
            y_pred: Predicted values
            set_name: Name of dataset (e.g., "Train", "Test")
        """
        rmse = MetricsCalculator.calculate_rmse(y_true, y_pred)
        mae = MetricsCalculator.calculate_mae(y_true, y_pred)
        mape = MetricsCalculator.calculate_mape(y_true, y_pred)
        direction_acc = MetricsCalculator.calculate_direction_accuracy(y_true, y_pred)
        
        print(f"\n{set_name} Set Metrics:")
        print(f"  RMSE:                 {rmse:.6f}")
        print(f"  MAE:                  {mae:.6f}")
        print(f"  MAPE:                 {mape:.4f}%")
        print(f"  Direction Accuracy:   {direction_acc:.2f}%")


class Visualizer:
    """Visualization utilities"""
    
    @staticmethod
    def plot_actual_vs_predicted(y_true: np.ndarray, y_pred: np.ndarray,
                                  save_path: str = None):
        """
        Plot actual vs predicted values
        
        Args:
            y_true: True values
            y_pred: Predicted values
            save_path: Path to save plot
        """
        plt.figure(figsize=(14, 6))
        
        x = np.arange(len(y_true))
        plt.plot(x, y_true, label='Actual Price', marker='o', linestyle='-', 
                 linewidth=2, markersize=4, alpha=0.7)
        plt.plot(x, y_pred, label='Predicted Price', marker='s', linestyle='--',
                 linewidth=2, markersize=4, alpha=0.7)
        
        plt.title('Actual vs Predicted Stock Prices', fontsize=14, fontweight='bold')
        plt.xlabel('Time Step')
        plt.ylabel('Stock Price (Normalized)')
        plt.legend(fontsize=11)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Plot saved to {save_path}")
        
        plt.show()
    
    @staticmethod
    def plot_residuals(y_true: np.ndarray, y_pred: np.ndarray,
                       save_path: str = None):
        """
        Plot residuals and error distribution
        
        Args:
            y_true: True values
            y_pred: Predicted values
            save_path: Path to save plot
        """
        residuals = y_true.flatten() - y_pred.flatten()
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Residuals over time
        axes[0].plot(residuals, marker='o', linestyle='-', linewidth=1, markersize=4)
        axes[0].axhline(y=0, color='r', linestyle='--', linewidth=2)
        axes[0].set_title('Residuals Over Time', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Time Step')
        axes[0].set_ylabel('Residual')
        axes[0].grid(True, alpha=0.3)
        
        # Residuals histogram
        axes[1].hist(residuals, bins=30, edgecolor='black', alpha=0.7)
        axes[1].set_title('Distribution of Residuals', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Residual Value')
        axes[1].set_ylabel('Frequency')
        axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Plot saved to {save_path}")
        
        plt.show()
    
    @staticmethod
    def plot_stock_price_history(data: pd.DataFrame, train_test_split: int = None,
                                 save_path: str = None):
        """
        Plot historical stock prices with train/test split
        
        Args:
            data: DataFrame with Close prices
            train_test_split: Index where train and test sets split
            save_path: Path to save plot
        """
        plt.figure(figsize=(14, 6))
        
        if train_test_split is not None:
            plt.plot(data.index[:train_test_split], data.iloc[:train_test_split],
                    label='Train Data', linewidth=2, color='blue')
            plt.plot(data.index[train_test_split:], data.iloc[train_test_split:],
                    label='Test Data', linewidth=2, color='orange')
            plt.axvline(x=data.index[train_test_split], color='red', linestyle='--',
                       linewidth=2, label='Train/Test Split')
        else:
            plt.plot(data.index, data, linewidth=2, color='blue')
        
        plt.title('Stock Price History', fontsize=14, fontweight='bold')
        plt.xlabel('Date')
        plt.ylabel('Price ($)')
        plt.legend(fontsize=11)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Plot saved to {save_path}")
        
        plt.show()


def save_predictions_to_csv(y_true: np.ndarray, y_pred: np.ndarray,
                            dates: np.ndarray, filepath: str):
    """
    Save predictions to CSV file
    
    Args:
        y_true: True values
        y_pred: Predicted values
        dates: Corresponding dates
        filepath: Output CSV path
    """
    df = pd.DataFrame({
        'Date': dates,
        'Actual_Price': y_true.flatten(),
        'Predicted_Price': y_pred.flatten(),
        'Error': y_true.flatten() - y_pred.flatten(),
        'Error_Percentage': ((y_true.flatten() - y_pred.flatten()) / y_true.flatten() * 100)
    })
    
    df.to_csv(filepath, index=False)
    print(f"Predictions saved to {filepath}")
    return df
