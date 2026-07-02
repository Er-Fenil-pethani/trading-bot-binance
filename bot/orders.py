"""
Order placement logic.
"""

from binance.enums import (
    SIDE_BUY,
    SIDE_SELL,
    ORDER_TYPE_MARKET,
    ORDER_TYPE_LIMIT,
    TIME_IN_FORCE_GTC,
)

from bot.client import BinanceClient

client = BinanceClient()


class OrderService:

    @staticmethod
    def place_market_order(symbol, side, quantity):

        return client.place_order(
            symbol=symbol,
            side=SIDE_BUY if side == "BUY" else SIDE_SELL,
            type=ORDER_TYPE_MARKET,
            quantity=quantity,
        )

    @staticmethod
    def place_limit_order(symbol, side, quantity, price):

        return client.place_order(
            symbol=symbol,
            side=SIDE_BUY if side == "BUY" else SIDE_SELL,
            type=ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC,
        )