import pandas as pd
import numpy as np
from datetime import datetime
import os

# Import project modules
from exchange.binance_connector import BinanceConnector
from strategies.ma_crossover import MACrossoverStrategy
import config

def run_backtest():
    """
    Runs a backtest of a trading strategy on historical data.
    """
    print("--- Starting Backtest ---")

    # 1. Initialize Exchange Connector
    # For backtesting, we don't need real API keys, but the connector requires them.
    # We can use placeholder keys as we are only fetching public data.
    # For backtesting, we use the live exchange for fetching public data,
    # as it's more reliable than the testnet. No real keys are needed for this.
    connector = BinanceConnector(
        api_key="BACKTEST_KEY",
        api_secret="BACKTEST_SECRET",
        mode='live'  # Use live mode for fetching public data, it's more reliable
    )

    # 2. Fetch Historical Data
    # Check for local sample data first to avoid API issues.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    local_data_path = os.path.join(script_dir, 'data', 'sample_btc_usdt.csv')
    if os.path.exists(local_data_path):
        print(f"Loading historical data from local file: {local_data_path}")
        data = pd.read_csv(local_data_path, parse_dates=['timestamp'], index_col='timestamp')
    else:
        print(f"Fetching historical data for {config.TRADING_PAIR} from the exchange...")
        data = connector.fetch_ohlcv(
            symbol=config.TRADING_PAIR,
            timeframe=config.TIMEFRAME,
            since=config.BACKTEST_START_DATE + 'T00:00:00Z',
            limit=5000  # Fetch a good amount of data
        )

    if data is None or data.empty:
        print("Could not fetch or load historical data. Aborting backtest.")
        return

    print(f"Successfully fetched {len(data)} data points.")

    # 3. Initialize Strategy
    if config.STRATEGY_NAME == 'ma_crossover':
        strategy = MACrossoverStrategy(params=config.MA_CROSSOVER)
    else:
        print(f"Strategy '{config.STRATEGY_NAME}' is not supported.")
        return

    # 4. Generate Trading Signals
    print("Generating trading signals...")
    signals_df = strategy.generate_signals(data)

    # 5. Simulate Trades and Calculate Performance
    print("Simulating trades and calculating performance...")
    initial_capital = config.BACKTEST_INITIAL_CAPITAL
    capital = initial_capital
    position = 0  # Represents the amount of the base currency (e.g., BTC)
    trades = []

    for i in range(len(signals_df)):
        signal = signals_df['signal'].iloc[i]
        price = signals_df['close'].iloc[i]

        if signal == 'buy' and capital > 0:
            # Buy with all available capital
            amount_to_buy = (capital / price) * (1 - 0.001) # Simulate trading fee
            position = amount_to_buy
            capital = 0
            trades.append({
                'timestamp': signals_df.index[i],
                'type': 'buy',
                'price': price,
                'amount': position,
                'capital': capital
            })
            print(f"BUY: {signals_df.index[i]} at {price:.2f}")

        elif signal == 'sell' and position > 0:
            # Sell all current position
            capital = position * price * (1 - 0.001) # Simulate trading fee
            trades.append({
                'timestamp': signals_df.index[i],
                'type': 'sell',
                'price': price,
                'amount': position,
                'capital': capital
            })
            position = 0
            print(f"SELL: {signals_df.index[i]} at {price:.2f}")

    # 6. Final Performance Evaluation
    final_capital = capital
    if position > 0:
        # If still in a position, calculate its value at the last price
        final_capital = position * signals_df['close'].iloc[-1]

    total_return = (final_capital - initial_capital) / initial_capital * 100

    print("\n--- Backtest Results ---")
    print(f"Initial Capital: ${initial_capital:,.2f}")
    print(f"Final Capital: ${final_capital:,.2f}")
    print(f"Total Return: {total_return:.2f}%")

    if trades:
        trades_df = pd.DataFrame(trades)

        # Calculate Win Rate
        sell_prices = trades_df[trades_df['type'] == 'sell']['price']
        buy_prices = trades_df[trades_df['type'] == 'buy']['price']

        # We need to align buys and sells to calculate wins/losses
        wins = 0
        if len(sell_prices) > 0 and len(buy_prices) > 0:
            # Simplistic win calculation for this example
            # Assumes each sell corresponds to the previous buy
            last_buy_price = 0
            for index, trade in trades_df.iterrows():
                if trade['type'] == 'buy':
                    last_buy_price = trade['price']
                elif trade['type'] == 'sell' and last_buy_price > 0:
                    if trade['price'] > last_buy_price:
                        wins += 1

            num_closed_trades = len(sell_prices)
            win_rate = (wins / num_closed_trades) * 100 if num_closed_trades > 0 else 0
            print(f"Number of Trades: {num_closed_trades}")
            print(f"Win Rate: {win_rate:.2f}%")

        # 7. Save Trade History
        if not os.path.exists('data'):
            os.makedirs('data')

        trade_history_path = os.path.join('data', 'backtest_trade_history.csv')
        trades_df.to_csv(trade_history_path, index=False)
        print(f"\nTrade history saved to {trade_history_path}")
    else:
        print("No trades were executed during the backtest.")

    print("--- Backtest Finished ---")

if __name__ == '__main__':
    run_backtest()