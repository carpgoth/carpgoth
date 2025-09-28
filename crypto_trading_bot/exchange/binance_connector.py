import ccxt
import pandas as pd
from datetime import datetime

class BinanceConnector:
    """
    A connector to the Binance exchange API.
    Handles connection, data fetching, and order execution.
    """

    def __init__(self, api_key, api_secret, mode='testnet'):
        """
        Initializes the BinanceConnector.

        Args:
            api_key (str): The API key for the Binance account.
            api_secret (str): The API secret for the Binance account.
            mode (str): The trading mode, either 'testnet' or 'live'.
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.mode = mode
        self.exchange = self._connect()

    def _connect(self):
        """
        Connects to the Binance exchange using the ccxt library.
        Sets the sandbox mode based on the selected trading mode.
        """
        try:
            exchange = getattr(ccxt, 'binance')({
                'apiKey': self.api_key,
                'secret': self.api_secret,
            })
            if self.mode == 'testnet':
                exchange.set_sandbox_mode(True)
            print(f"Successfully connected to Binance in {self.mode} mode.")
            return exchange
        except Exception as e:
            print(f"Error connecting to Binance: {e}")
            return None

    def fetch_ohlcv(self, symbol, timeframe='1h', since=None, limit=100):
        """
        Fetches historical OHLCV (Open, High, Low, Close, Volume) data.

        Args:
            symbol (str): The trading pair symbol (e.g., 'BTC/USDT').
            timeframe (str): The timeframe for the candles (e.g., '1h', '4h').
            since (str, optional): The start date for fetching data (e.g., '2023-01-01T00:00:00Z').
            limit (int, optional): The maximum number of candles to fetch.

        Returns:
            pandas.DataFrame: A DataFrame containing the OHLCV data, or None if an error occurs.
        """
        if not self.exchange:
            return None
        try:
            since_timestamp = self.exchange.parse8601(since) if since else None
            ohlcv = self.exchange.fetch_ohlcv(symbol, timeframe, since=since_timestamp, limit=limit)
            df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            df.set_index('timestamp', inplace=True)
            return df
        except Exception as e:
            print(f"Error fetching OHLCV data for {symbol}: {e}")
            return None

    def get_balance(self, currency='USDT'):
        """
        Fetches the account balance for a specific currency.

        Args:
            currency (str): The currency to fetch the balance for (e.g., 'USDT').

        Returns:
            float: The available balance for the specified currency, or 0 if an error occurs.
        """
        if not self.exchange:
            return 0
        try:
            balance = self.exchange.fetch_balance()
            return balance['free'][currency]
        except Exception as e:
            print(f"Error fetching balance for {currency}: {e}")
            return 0

    def create_market_order(self, symbol, side, amount):
        """
        Creates a market order on the exchange.

        Args:
            symbol (str): The trading pair symbol.
            side (str): The order side, 'buy' or 'sell'.
            amount (float): The amount of the base currency to buy or sell.

        Returns:
            dict: The order information from the exchange, or None if an error occurs.
        """
        if not self.exchange:
            return None
        try:
            order = self.exchange.create_market_order(symbol, side, amount)
            print(f"Successfully placed a {side} order for {amount} {symbol.split('/')[0]}.")
            return order
        except Exception as e:
            print(f"Error creating market order for {symbol}: {e}")
            return None