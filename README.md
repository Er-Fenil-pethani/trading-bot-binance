# Binance Futures Testnet Trading Bot

A Python CLI application to place BUY/SELL Market and Limit orders on Binance Futures Testnet.

## Features

- Market Orders
- Limit Orders
- BUY / SELL
- Input Validation
- Logging
- Exception Handling

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_SECRET_KEY=YOUR_SECRET_KEY
```

## Run

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 100000
```

Logs are stored in:

```
logs/trading.log
```