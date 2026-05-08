# Quick Start Guide - LSTM Stock Price Prediction

## 🚀 Get Started in 5 Minutes

### 1. Install Dependencies
```powershell
# Windows PowerShell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run Training
```powershell
python train.py
```

This will:
- ✓ Download Apple stock data
- ✓ Preprocess and normalize
- ✓ Build LSTM model
- ✓ Train for 100 epochs
- ✓ Generate predictions
- ✓ Create visualizations
- ✓ Save results

**Expected Runtime**: 5-10 minutes (depending on your machine)

### 3. View Results
Results will be saved in:
- `models/lstm_model.h5` - Trained model
- `results/plots/` - All visualizations
- `results/predictions.csv` - Predictions data

### 4. Jupyter Notebook (Interactive)
```powershell
jupyter notebook notebooks/LSTM_Stock_Prediction.ipynb
```

Then:
- Run cells sequentially (Shift+Enter)
- Modify hyperparameters as needed
- Analyze results interactively

---

## 📊 Key Files Explained

| File | Purpose |
|------|---------|
| `train.py` | Main training script (start here!) |
| `models/lstm_model.py` | LSTM model architecture |
| `models/data_preprocessing.py` | Data loading & preprocessing |
| `models/utils.py` | Metrics & visualization utilities |
| `notebooks/LSTM_Stock_Prediction.ipynb` | Interactive analysis notebook |
| `README.md` | Full documentation |

---

## 🔧 Customize the Project

### Change Stock Symbol
In `train.py` or notebook, modify:
```python
X_train, X_test, y_train, y_test, scaler = preprocessor.preprocess_pipeline(
    symbol='MSFT',  # Change from AAPL to MSFT, GOOGL, TSLA, etc.
    start='2019-01-01',
    end='2024-01-01'
)
```

### Adjust Model Architecture
In `train.py`:
```python
lstm_model = LSTMModel(sequence_length=60, num_units=[100, 50])  # More/fewer units
lstm_model.build_model(input_shape)
```

### Change Training Parameters
```python
history = lstm_model.train(
    X_train, y_train,
    epochs=200,          # Increase for more training
    batch_size=64,       # Larger batches = faster, less stable
    validation_split=0.2
)
```

---

## 📈 Expected Performance

- **Training RMSE**: ~2-3%
- **Test RMSE**: ~3-4%
- **Direction Accuracy**: 65-75%
- **Training Time**: 5-10 minutes on CPU

*Results vary based on data and hyperparameters*

---

## ⚠️ Troubleshooting

### Error: "ModuleNotFoundError: No module named 'tensorflow'"
```powershell
pip install tensorflow keras
```

### Error: "yfinance not found"
```powershell
pip install yfinance
```

### No internet connection?
Pre-download data as CSV:
```python
preprocessor.load_csv('data/stock_data.csv')
```

### GPU not detected?
CPU is fine! TensorFlow will use CPU automatically.
For GPU: Install `tensorflow-gpu`

---

## 📝 Next Steps

1. ✓ Run `train.py` to see basic results
2. ✓ Open Jupyter notebook for interactive exploration
3. ✓ Modify datasets/hyperparameters
4. ✓ Analyze visualizations in `results/plots/`
5. ✓ Prepare presentation (see `SUBMISSION_CHECKLIST.md`)

---

## 📚 Resources

- **LSTM Theory**: https://colah.github.io/posts/2015-08-Understanding-LSTMs/
- **TensorFlow/Keras**: https://keras.io/
- **Stock Data**: https://finance.yahoo.com/
- **Time Series**: https://www.tensorflow.org/tutorials/structured_data/time_series

---

## ✨ Tips for Success

1. **Start Simple**: Run the basic pipeline first
2. **Understand Data**: Spend time exploring the data
3. **Iterate**: Try different architectures and hyperparameters
4. **Visualize**: Look at plots to understand model behavior
5. **Document**: Keep notes on what works and what doesn't
6. **Test Different Stocks**: See how model performs on different data
7. **Read Errors Carefully**: Error messages often point to the solution

---

## 🎯 Project Timeline

- **Week 1-2**: Understand LSTM theory, explore data
- **Week 2-3**: Implement and train model
- **Week 3-4**: Experiment with improvements
- **Week 4**: Prepare presentation and report
- **04/05/2026**: Submit and present!

---

**Questions?** Check `README.md` for detailed documentation.

Good luck! 🚀
