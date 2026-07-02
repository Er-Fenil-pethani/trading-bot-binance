"""
Binance Futures client wrapper.
"""

from binance.client import Client
from binance.exceptions import BinanceAPIException

from bot.config import API_KEY, API_SECRET
from bot.logging_config import setup_logger
from bot.exceptions import OrderPlacementError

logger = setup_logger()


class BinanceClient:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def place_order(self, **kwargs):
        try:
            logger.info(f"Order Request: {kwargs}")

            response = self.client.futures_create_order(**kwargs)

            logger.info(f"Order Response: {response}")

            return response

        except BinanceAPIException as e:
            logger.error(str(e))
            raise OrderPlacementError(str(e))

        except Exception as e:
            logger.exception(e)
            raise OrderPlacementError(str(e))