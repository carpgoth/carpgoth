# -------------------
# Exchange Connection
# -------------------
# Select the exchange to connect to.
# Options: 'binance', 'coinbase'
EXCHANGE = 'binance'

# Select the trading mode.
# Options: 'testnet', 'live'
TRADING_MODE = 'testnet'

# API and secret keys for the selected exchange.
# It's recommended to use environment variables for security.
# For example, os.getenv('BINANCE_API_KEY')
API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"

# -------------------
# Trading Parameters
# -------------------
# The trading pair to use (e.g., 'BTC/USDT').
TRADING_PAIR = 'BTC/USDT'

# The timeframe for candlestick data (e.g., '1h', '4h', '1d').
TIMEFRAME = '1h'

# The percentage of the available balance to use for each trade.
POSITION_SIZE_PERCENTAGE = 0.1  # 10% of available balance

# -------------------
# Strategy Settings
# -------------------
# The name of the strategy to use.
STRATEGY_NAME = 'ma_crossover'

# Parameters for the Moving Average Crossover strategy.
MA_CROSSOVER = {
    'short_window': 20,
    'long_window': 50
}

# Parameters for the RSI strategy (if you choose to implement it).
RSI = {
    'period': 14,
    'overbought_threshold': 70,
    'oversold_threshold': 30
}

# -------------------
# Risk Management
# -------------------
# The percentage to set the stop-loss from the entry price.
STOP_LOSS_PERCENTAGE = 0.02  # 2% stop-loss

# The percentage to set the take-profit from the entry price.
TAKE_PROFIT_PERCENTAGE = 0.05  # 5% take-profit

# Whether to use a trailing stop-loss.
USE_TRAILING_STOP_LOSS = False
TRAILING_STOP_LOSS_PERCENTAGE = 0.01  # 1% trailing stop-loss

# -------------------
# Bot Settings
# -------------------
# The delay in seconds between each check for trading signals in live mode.
LOOP_DELAY_SECONDS = 300  # 5 minutes

# -------------------
# Backtesting Settings
# -------------------
# The starting date for backtesting (YYYY-MM-DD).
BACKTEST_START_DATE = '2023-01-01'

# The initial capital for backtesting.
BACKTEST_INITIAL_CAPITAL = 10000