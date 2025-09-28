import getpass
import sys
import os

# Adjust path to import from subdirectories
# This is a common pattern for making a project's modules importable
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import config
from backtester import run_backtest
from trader import run_trader

def prompt_for_api_keys():
    """
    Prompts the user to enter their API key and secret if they are not
    already set in the config file.
    """
    if config.API_KEY == "YOUR_API_KEY" or not config.API_KEY:
        print("API Key not found in config.py.")
        config.API_KEY = input("Please enter your Binance API Key: ")

    if config.API_SECRET == "YOUR_API_SECRET" or not config.API_SECRET:
        print("API Secret not found in config.py.")
        # Use getpass to hide the secret key as it's typed
        config.API_SECRET = getpass.getpass("Please enter your Binance API Secret: ")

def main():
    """
    The main entry point for the crypto trading bot.
    Allows the user to choose between backtesting and live trading.
    """
    print("--- Welcome to the Crypto Trading Bot ---")
    print("Please choose a mode to run:")
    print("1. Backtest: Simulate the strategy on historical data.")
    print("2. Live Trade: Run the bot with real or testnet funds.")

    while True:
        choice = input("Enter your choice (1 or 2): ")
        if choice in ['1', '2']:
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

    if choice == '1':
        # --- Run Backtest ---
        print("\nStarting in Backtest mode...")
        run_backtest()

    elif choice == '2':
        # --- Run Live Trader ---
        print("\nStarting in Live Trading mode...")

        # Prompt for keys if not set
        prompt_for_api_keys()

        # Confirm with the user before starting live trading
        print("\n--- WARNING ---")
        print(f"You are about to start live trading in {config.TRADING_MODE.upper()} mode.")
        print(f"Trading Pair: {config.TRADING_PAIR}")
        print(f"Strategy: {config.STRATEGY_NAME}")
        print(f"Position Size: {config.POSITION_SIZE_PERCENTAGE * 100}% of available balance.")

        confirm = input("Are you sure you want to continue? (yes/no): ").lower()

        if confirm == 'yes':
            run_trader()
        else:
            print("Live trading aborted by user.")

if __name__ == '__main__':
    main()