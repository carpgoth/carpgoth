from abc import ABC, abstractmethod
import pandas as pd

class BaseStrategy(ABC):
    """
    An abstract base class for all trading strategies.
    This class ensures that all strategies have a consistent interface.
    """

    def __init__(self, params: dict):
        """
        Initializes the base strategy with a set of parameters.

        Args:
            params (dict): A dictionary of parameters for the strategy.
        """
        self.params = params

    @abstractmethod
    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Generates trading signals based on the input data.
        This method must be implemented by all subclasses.

        Args:
            data (pd.DataFrame): A DataFrame containing OHLCV data with a timestamp index.

        Returns:
            pd.DataFrame: The input DataFrame with an added 'signal' column.
                          The 'signal' can be 'buy', 'sell', or 'hold'.
        """
        pass