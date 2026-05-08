"""
Main training script for LSTM Stock Price Prediction
Runs complete pipeline: data preparation, model training, evaluation
"""

import os
import numpy as np
from models.data_preprocessing import DataPreprocessor
from models.lstm_model import LSTMModel
from models.utils import MetricsCalculator, Visualizer, save_predictions_to_csv


def main():
    """Main training pipeline"""
    
    print("=" * 70)
    print("LSTM Stock Price Prediction - Training Pipeline")
    print("=" * 70)
    
    # ====== 1. DATA PREPROCESSING ======
    print("\n[STEP 1] DATA PREPROCESSING")
    print("-" * 70)
    
    preprocessor = DataPreprocessor(sequence_length=60)
    
    # Fetch stock data from Yahoo Finance
    try:
        X_train, X_test, y_train, y_test, scaler = preprocessor.preprocess_pipeline(
            symbol='AAPL',
            start='2019-01-01',
            end='2024-01-01',
            test_size=0.2
        )
        print("✓ Data preprocessing completed successfully")
    except Exception as e:
        print(f"✗ Error during data preprocessing: {e}")
        return
    
    # ====== 2. MODEL BUILDING ======
    print("\n[STEP 2] MODEL BUILDING")
    print("-" * 70)
    
    lstm_model = LSTMModel(sequence_length=60, num_units=[50, 50])
    input_shape = (X_train.shape[1], X_train.shape[2])
    lstm_model.build_model(input_shape)
    print("✓ Model architecture built successfully")
    
    # ====== 3. MODEL TRAINING ======
    print("\n[STEP 3] MODEL TRAINING")
    print("-" * 70)
    
    try:
        history = lstm_model.train(
            X_train, y_train,
            epochs=100,
            batch_size=32,
            validation_split=0.2
        )
        print("✓ Model training completed successfully")
    except Exception as e:
        print(f"✗ Error during training: {e}")
        return
    
    # ====== 4. MODEL EVALUATION ======
    print("\n[STEP 4] MODEL EVALUATION")
    print("-" * 70)
    
    # Training set evaluation
    y_train_pred = lstm_model.predict(X_train)
    MetricsCalculator.print_metrics(y_train, y_train_pred, set_name="Training")
    
    # Test set evaluation
    y_test_pred = lstm_model.predict(X_test)
    MetricsCalculator.print_metrics(y_test, y_test_pred, set_name="Test")
    
    print("✓ Model evaluation completed")
    
    # ====== 5. PREDICTIONS AND INVERSE TRANSFORM ======
    print("\n[STEP 5] PREDICTIONS & INVERSE TRANSFORM")
    print("-" * 70)
    
    # Inverse transform predictions back to original scale
    y_train_pred_original = scaler.inverse_transform(y_train_pred)
    y_test_pred_original = scaler.inverse_transform(y_test_pred)
    y_train_original = scaler.inverse_transform(y_train)
    y_test_original = scaler.inverse_transform(y_test)
    
    print("✓ Predictions converted back to original scale")
    
    # ====== 6. VISUALIZATION ======
    print("\n[STEP 6] GENERATING VISUALIZATIONS")
    print("-" * 70)
    
    # Create results directory if it doesn't exist
    results_dir = os.path.join(os.path.dirname(__file__), 'results', 'plots')
    os.makedirs(results_dir, exist_ok=True)
    
    # Plot training history
    lstm_model.plot_training_history(
        save_path=os.path.join(results_dir, 'training_history.png')
    )
    
    # Plot actual vs predicted (test set)
    Visualizer.plot_actual_vs_predicted(
        y_test_original, y_test_pred_original,
        save_path=os.path.join(results_dir, 'actual_vs_predicted.png')
    )
    
    # Plot residuals
    Visualizer.plot_residuals(
        y_test_original, y_test_pred_original,
        save_path=os.path.join(results_dir, 'residuals.png')
    )
    
    print("✓ Visualizations generated successfully")
    
    # ====== 7. SAVE RESULTS ======
    print("\n[STEP 7] SAVING RESULTS")
    print("-" * 70)
    
    # Save model
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'lstm_model.h5')
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    lstm_model.save_model(model_path)
    
    # Save predictions
    predictions_path = os.path.join(results_dir, '..', 'predictions.csv')
    os.makedirs(os.path.dirname(predictions_path), exist_ok=True)
    
    # Create date indices for predictions
    test_dates = np.arange(len(y_test_pred_original))
    save_predictions_to_csv(y_test_original, y_test_pred_original, 
                            test_dates, predictions_path)
    
    print("✓ All results saved successfully")
    
    # ====== SUMMARY ======
    print("\n" + "=" * 70)
    print("TRAINING PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 70)
    print(f"\nModel saved: {model_path}")
    print(f"Visualizations saved: {results_dir}/")
    print(f"Predictions saved: {predictions_path}")
    print("\n" + "=" * 70)


if __name__ == '__main__':
    main()
