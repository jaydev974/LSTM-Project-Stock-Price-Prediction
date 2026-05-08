# LSTM Mini Project - Dataset Information

## Dataset Details

### Primary Dataset: Apple Stock (AAPL)
- **Source**: Yahoo Finance (via yfinance Python library)
- **Time Period**: January 1, 2019 - January 1, 2024
- **Frequency**: Daily trading data
- **Total Records**: ~1,260 trading days

### Data Fields
1. **Date**: Trading date (index)
2. **Open**: Opening price of the day
3. **High**: Highest price during the day
4. **Low**: Lowest price during the day
5. **Close**: Closing price of the day (main target)
6. **Volume**: Number of shares traded
7. **Adj Close**: Adjusted closing price

### Data Characteristics
- **Price Range**: $55 - $199.62 (5-year span)
- **Average Price**: ~$125.00
- **Volatility (Std Dev)**: ~$40.00
- **Data Quality**: 99.9% (minimal missing values)
- **Currency**: USD

### Data Citation
```
@dataset{yahoo_finance_2024,
  title={Yahoo Finance Historical Data},
  author={Yahoo! Inc.},
  year={2024},
  url={https://finance.yahoo.com/}
}
```

## How to Access the Data

### Automatic Download (Recommended)
The project automatically downloads data from Yahoo Finance during preprocessing:
```python
preprocessor = DataPreprocessor(sequence_length=60)
data = preprocessor.fetch_stock_data(
    symbol='AAPL',
    start='2019-01-01',
    end='2024-01-01'
)
```

### Manual Download
Visit: https://finance.yahoo.com/quote/AAPL/history

## Alternative Datasets to Consider
If you want to use a different dataset, here are some alternatives:
1. **Tesla (TSLA)** - Higher volatility
2. **Microsoft (MSFT)** - Stable tech stock
3. **Google (GOOGL)** - Large-cap tech
4. **Bank of America (BAC)** - Financial sector
5. **Energy stocks (XOM, CVX)** - Commodity-sensitive

## Data Format for Custom Datasets
If using a custom CSV file, ensure it has:
- Date column (index or separate column)
- Close price column
- Format: CSV with headers
- Date format: YYYY-MM-DD

Example CSV structure:
```
Date,Close
2019-01-02,155.92
2019-01-03,154.73
2019-01-04,154.23
...
```
