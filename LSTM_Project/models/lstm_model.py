"""
LSTM Model Architecture and Training
Implements Long Short-Term Memory network for time series prediction
"""

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from typing import Tuple, Callable
import matplotlib.pyplot as plt


class LSTMModel:
    """LSTM model for stock price prediction"""
    
    def __init__(self, sequence_length: int = 60, num_units: list = None):
        """
        Initialize LSTM model
        
        Args:
            sequence_length: Length of input sequences
            num_units: List of LSTM units for each layer [50, 50]
        """
        self.sequence_length = sequence_length
        self.num_units = num_units or [50, 50]
        self.model = None
        self.history = None
        
    def build_model(self, input_shape: Tuple[int, int]) -> Sequential:
        """
        Build LSTM neural network architecture
        
        Args:
            input_shape: Tuple of (sequence_length, num_features)
            
        Returns:
            Compiled Keras Sequential model
        """
        print("Building LSTM model...")
        self.model = Sequential([
            # First LSTM layer
            LSTM(units=self.num_units[0], activation='relu', 
                 input_shape=input_shape, return_sequences=True),
            Dropout(0.2),
            
            # Second LSTM layer
            LSTM(units=self.num_units[1], activation='relu',
                 return_sequences=False),
            Dropout(0.2),
            
            # Dense layers
            Dense(units=25, activation='relu'),
            Dense(units=1)  # Output layer (price prediction)
        ])
        
        # Compile model
        optimizer = Adam(learning_rate=0.001)
        self.model.compile(optimizer=optimizer, loss='mse', metrics=['mae'])
        
        # Print model summary
        print("\nModel Architecture:")
        self.model.summary()
        
        return self.model
    
    def train(self, X_train: np.ndarray, y_train: np.ndarray,
              epochs: int = 50, batch_size: int = 32,
              validation_split: float = 0.2) -> dict:
        """
        Train LSTM model
        
        Args:
            X_train: Training input sequences
            y_train: Training target values
            epochs: Number of training epochs
            batch_size: Batch size for training
            validation_split: Fraction of data to use for validation
            
        Returns:
            Training history dictionary
        """
        if self.model is None:
            raise ValueError("Model not built. Call build_model() first.")
        
        print(f"\nTraining model for {epochs} epochs...")
        
        # Callbacks for better training
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True),
            ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=5, min_lr=1e-7)
        ]
        
        self.history = self.model.fit(
            X_train, y_train,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=validation_split,
            callbacks=callbacks,
            verbose=1
        )
        
        print("Training completed!")
        return self.history.history
    
    def evaluate(self, X_test: np.ndarray, y_test: np.ndarray) -> Tuple[float, float]:
        """
        Evaluate model on test set
        
        Args:
            X_test: Test input sequences
            y_test: Test target values
            
        Returns:
            Tuple of (loss, mae)
        """
        print("\nEvaluating model on test set...")
        loss, mae = self.model.evaluate(X_test, y_test, verbose=0)
        print(f"Test Loss (MSE): {loss:.6f}")
        print(f"Test MAE: {mae:.6f}")
        return loss, mae
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """
        Make predictions
        
        Args:
            X: Input sequences
            
        Returns:
            Predictions array
        """
        return self.model.predict(X, verbose=0)
    
    def plot_training_history(self, save_path: str = None):
        """
        Plot training and validation loss
        
        Args:
            save_path: Path to save plot (optional)
        """
        if self.history is None:
            raise ValueError("No training history available.")
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 4))
        
        # Loss plot
        axes[0].plot(self.history.history['loss'], label='Train Loss', linewidth=2)
        axes[0].plot(self.history.history['val_loss'], label='Validation Loss', linewidth=2)
        axes[0].set_title('Model Loss', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Epoch')
        axes[0].set_ylabel('Loss (MSE)')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        
        # MAE plot
        axes[1].plot(self.history.history['mae'], label='Train MAE', linewidth=2)
        axes[1].plot(self.history.history['val_mae'], label='Validation MAE', linewidth=2)
        axes[1].set_title('Model MAE', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('MAE')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Plot saved to {save_path}")
        
        plt.show()
    
    def save_model(self, filepath: str):
        """
        Save trained model
        
        Args:
            filepath: Path to save model (.h5 format)
        """
        if self.model is None:
            raise ValueError("Model not built.")
        self.model.save(filepath)
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath: str):
        """
        Load trained model
        
        Args:
            filepath: Path to load model from
        """
        from tensorflow.keras.models import load_model
        self.model = load_model(filepath)
        print(f"Model loaded from {filepath}")
