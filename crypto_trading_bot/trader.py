import time
import pandas as pd

# Import project modules
from exchange.binance_connector import BinanceConnector
from strategies.ma_crossover import MACrossoverStrategy
import config

def run_trader():
    """
    Runs the live trading bot.
    Connects to the exchange, fetches real-time data, and executes trades.
    """
    print("--- Starting Live Trading Bot ---")
    print(f"Mode: {config.TRADING_MODE.upper()}")

    # 1. Initialize Exchange Connector
    # Ensure API keys are set in the config file.
    if config.API_KEY == "YOUR_API_KEY" or config.API_SECRET == "YOUR_API_SECRET":
        print("Error: API key and secret are not set in config.py.")
        print("Please add your Binance API credentials to run the live trader.")
        return

    connector = BinanceConnector(
        api_key=config.API_KEY,
        api_secret=config.API_SECRET,
        mode=config.TRADING_MODE
    )

    # 2. Initialize Strategy
    if config.STRATEGY_NAME == 'ma_crossover':
        strategy = MACrossoverStrategy(params=config.MA_CROSSOVER)
    else:
        print(f"Strategy '{config.STRATEGY_NAME}' is not supported.")
        return

    # 3. Main Trading Loop
    print("Starting trading loop...")
    while True:
        try:
            # Fetch latest data
            print(f"Fetching latest data for {config.TRADING_PAIR}...")
            data = connector.fetch_ohlcv(
                symbol=config.TRADING_PAIR,
                timeframe=config.TIMEFRAME,
                limit=config.MA_CROSSOVER['long_window'] + 5 # Fetch enough data for MA calculation
            )

            if data is None or data.empty:
                print("Could not fetch data. Retrying in a moment...")
                time.sleep(60)
                continue

            # Generate signals
            signals_df = strategy.generate_signals(data)
            latest_signal = signals_df['signal'].iloc[-1]
            latest_price = signals_df['close'].iloc[-1]

            print(f"Latest Signal for {config.TRADING_PAIR}: {latest_signal.upper()} at Price {latest_price:.2f}")

            # Get available balance (e.g., in USDT)
            quote_currency = config.TRADING_PAIR.split('/')[1]
            balance = connector.get_balance(currency=quote_currency)
            print(f"Available Balance: {balance:.2f} {quote_currency}")

            # Execute trades based on signal
            if latest_signal == 'buy' and balance > 0:
                # Position Sizing
                amount_to_invest = balance * config.POSITION_SIZE_PERCENTAGE
                if amount_to_invest > 10: # Minimum trade size check (e.g., > 10 USDT)
                    amount_to_buy = amount_to_invest / latest_price
                    print(f"Executing BUY order for {amount_to_buy:.6f} of {config.TRADING_PAIR.split('/')[0]}...")
                    connector.create_market_order(
                        symbol=config.TRADING_PAIR,
                        side='buy',
                        amount=amount_to_buy
                    )
                    # Note: Stop-loss/take-profit would be set here in a more advanced system
                    # For simplicity, we are just executing market orders.
                else:
                    print("Insufficient balance to place a meaningful order.")

            elif latest_signal == 'sell':
                # Check if we have the base currency to sell
                base_currency = config.TRADING_PAIR.split('/')[0]
                base_balance = connector.get_balance(currency=base_currency)
                if base_balance > 0:
                    print(f"Executing SELL order for {base_balance:.6f} of {base_currency}...")
                    connector.create_market_order(
                        symbol=config.TRADING_PAIR,
                        side='sell',
                        amount=base_balance
                    )
                else:
                    print("No position to sell.")

            # Wait for the next loop iteration
            print(f"Waiting for {config.LOOP_DELAY_SECONDS} seconds before the next check...")
            time.sleep(config.LOOP_DELAY_SECONDS)

        except Exception as e:
            print(f"An error occurred in the trading loop: {e}")
            print("Retrying in 60 seconds...")
            time.sleep(60)

if __name__ == '__main__':
    run_trader()