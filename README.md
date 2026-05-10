# 🚀 Crypto Breakout Scanner

A professional technical analysis scanner for detecting cryptocurrency breakouts.

## ✨ Features

✅ **Resistance Level Detection** - Auto-identify support/resistance  
✅ **Volume-Based Breakout Detection** - Confirm with volume spikes  
✅ **Price Pattern Recognition** - Triangles, flags, H&S, double tops  
✅ **Technical Indicators** - SMA, EMA, RSI, MACD, Bollinger Bands, ATR  
✅ **Multi-Exchange Support** - Binance, Coinbase, Kraken (via CCXT)  
✅ **Alert System** - Console, email, Discord notifications  

## 🚀 Quick Start

```bash
cd crypto_scanner
pip install -r requirements.txt
python main.py
```

## 📊 Usage Examples

```bash
# Single scan
python main.py

# Continuous monitoring (5-minute intervals)
python main.py --continuous --interval 300

# Specific pair
python main.py --pair BTC/USDT
```

## 🔧 Configuration

Edit `config.json` to:
- Set exchange API credentials
- Choose trading pairs
- Adjust analysis sensitivity
- Configure alert channels

## 📁 Project Structure

```
crypto_scanner/
├── main.py           # Entry point
├── config.json       # Configuration
├── requirements.txt  # Dependencies
└── README.md         # Documentation
```

For complete documentation, see `crypto_scanner/README.md`
