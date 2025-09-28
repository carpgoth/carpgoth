import pandas as pd
import numpy as np
from .base_strategy import BaseStrategy

class MACrossoverStrategy(BaseStrategy):
    """
    A Moving Average Crossover trading strategy.
    Generates buy signals when the short-term moving average crosses above the
    long-term moving average, and sell signals when it crosses below.
    """

    def __init__(self, params: dict):
        """
        Initializes the MA Crossover strategy with short and long window sizes.

        Args:
            params (dict): A dictionary containing 'short_window' and 'long_window'.
        """
        super().__init__(params)
        self.short_window = params.get('short_window', 20)
        self.long_window = params.get('long_window', 50)

    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Generates trading signals based on the MA Crossover logic.

        Args:
            data (pd.DataFrame): A DataFrame containing OHLCV data.

        Returns:
            pd.DataFrame: The input DataFrame with 'short_ma', 'long_ma', and 'signal' columns.
        """
        if 'close' not in data.columns:
            raise ValueError("Input data must contain a 'close' column.")

        # Create a copy to avoid modifying the original DataFrame
        signals_df = data.copy()

        # Calculate short and long moving averages
        signals_df['short_ma'] = signals_df['close'].rolling(window=self.short_window, min_periods=1).mean()
        signals_df['long_ma'] = signals_df['close'].rolling(window=self.long_window, min_periods=1).mean()

        # Initialize the signal column with 'hold'
        signals_df['signal'] = 'hold'

        # Generate signals
        # A buy signal is when the short MA crosses above the long MA
        # A sell signal is when the short MA crosses below the long MA
        signals_df.loc[signals_df['short_ma'] > signals_df['long_ma'], 'signal'] = 'buy'
        signals_df.loc[signals_df['short_ma'] < signals_df['long_ma'], 'signal'] = 'sell'

        # To get the exact crossover point, we can compare the current signal with the previous one.
        # A buy signal is generated on the candle where the crossover happens.
        # We shift the signal column to compare with the previous state.
        signals_df['previous_signal_state'] = signals_df['signal'].shift(1)

        # Determine the exact crossover points
        # If the current signal is 'buy' and the previous was 'sell' or 'hold', it's a buy signal.
        # If the current signal is 'sell' and the previous was 'buy', it's a sell signal.

        # Refined signal logic: only signal on the crossover candle
        buy_signals = (signals_df['signal'] == 'buy') & (signals_df['previous_signal_state'] != 'buy')
        sell_signals = (signals_df['signal'] == 'sell') & (signals_df['previous_signal_state'] != 'sell')

        signals_df['signal'] = 'hold' # Reset signals
        signals_df.loc[buy_signals, 'signal'] = 'buy'
        signals_df.loc[sell_signals, 'signal'] = 'sell'

        # Drop the helper column
        signals_df.drop(columns=['previous_signal_state'], inplace=True)

        return signals_df