# Python Crypto Trading Bot

This is a modular and beginner-friendly crypto trading bot that connects to the Binance exchange. It can run in both backtesting and live trading modes, allowing you to test strategies on historical data before deploying them with real or testnet funds.

## Features

- **Exchange Connection**: Connects to Binance via `ccxt`.
- **Trading Modes**: Supports both `testnet` (paper trading) and `live` trading.
- **Modular Strategies**: Easily add or customize trading strategies. Comes with a Moving Average Crossover strategy pre-built.
- **Backtesting**: Test your strategy on historical data to evaluate its performance.
- **Live Trading**: Execute trades in real-time based on your strategy.
- **Secure Configuration**: Separates sensitive information (like API keys) from the main logic.

## Getting Started

Follow these steps to set up and run the trading bot.

### 1. Installation

First, clone or download this project. Then, navigate to the project directory and install the required Python libraries using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 2. Configuration

All settings for the bot are located in the `config.py` file. Open this file and customize the parameters to fit your needs.

- **API Keys**:
  - For live or testnet trading, you need to provide your Binance API key and secret. It is highly recommended to create separate API keys for the testnet.
  - You can either set them directly in `config.py` or leave them as `"YOUR_API_KEY"` and the bot will prompt you to enter them securely when you run it.

- **Trading Mode**:
  - `TRADING_MODE`: Set to `'testnet'` to practice without real money, or `'live'` to trade with actual funds.

- **Trading Parameters**:
  - `TRADING_PAIR`: The crypto pair you want to trade (e.g., `'BTC/USDT'`).
  - `TIMEFRAME`: The chart timeframe to use (e.g., `'1h'`, `'4h'`).
  - `POSITION_SIZE_PERCENTAGE`: The percentage of your available balance to use for each trade.

- **Strategy**:
  - `STRATEGY_NAME`: The strategy you want to use (e.g., `'ma_crossover'`).
  - You can also tweak the strategy's parameters, like the moving average windows.

### 3. Running the Bot

The `main.py` script is the main entry point for the bot. To run it, execute the following command from the `crypto_trading_bot` directory:

```bash
python main.py
```

You will be prompted to choose between two modes:

1.  **Backtest**: This will simulate your chosen strategy on historical data. The results, including total return and a trade history, will be printed to the console. The trade history will also be saved to a CSV file in the `data/` directory.

2.  **Live Trade**: This will start the live trading bot. It will connect to your Binance account (either testnet or live) and begin executing trades based on your strategy. The bot will run in a continuous loop until you stop it.

## Disclaimer

**USE THIS BOT AT YOUR OWN RISK.** Automated trading is risky and can result in financial loss. This bot is provided for educational purposes and is not financial advice. Always start with `testnet` mode to ensure you understand how it works before considering live trading. The authors are not responsible for any financial losses you may incur.