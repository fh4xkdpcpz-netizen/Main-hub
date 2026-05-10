# Crypto Breakout Scanner

All files created on 2026-05-10

## 📂 Project Structure

```
crypto_scanner/
├── data/                    # CCXT exchange integration
├── analysis/                # Technical indicators & pattern recognition
├── scanner/                 # Main scanning engine
├── alerts/                  # Multi-channel notification system
├── main.py                  # Entry point
├── config.json              # Configuration template
├── requirements.txt         # Python dependencies
├── utils.py                 # Utility functions
└── README.md                # Full documentation
```

## 🚀 Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Configure API: Edit `config.json`
3. Run scanner: `python main.py`

## ✨ Features

✅ **Resistance Level Detection** - Auto-identify support/resistance  
✅ **Volume Analysis** - Confirm breakouts with volume spikes  
✅ **Pattern Recognition** - Triangles, Flags, H&S, Double Top/Bottom  
✅ **Multi-Channel Alerts** - Console, Email, Discord  
✅ **Multi-Exchange** - Binance, Coinbase, Kraken (via CCXT)  
✅ **Advanced Indicators** - RSI, MACD, Bollinger Bands, ATR, OBV  

## 📊 Core Modules

- **`data/fetch_data.py`** - CCXT exchange interface
- **`analysis/indicators.py`** - SMA, EMA, RSI, MACD, Bollinger Bands, ATR, OBV
- **`analysis/resistance.py`** - Support/resistance detection & breakout confirmation
- **`analysis/patterns.py`** - Triangle, flag, H&S, double top/bottom recognition
- **`analysis/volume_analysis.py`** - Volume surge & OBV trend detection
- **`scanner/breakout_scanner.py`** - Orchestration engine
- **`alerts/alert_system.py`** - Multi-channel notification system

For complete documentation, see README.md
