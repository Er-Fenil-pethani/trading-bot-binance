import argparse

from bot.orders import OrderService
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--qty", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.qty)
    price = validate_price(args.price)

    print("\n==========================")
    print("Order Summary")
    print("==========================")
    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")

    if price:
        print(f"Price    : {price}")

    print("\nSubmitting Order...\n")

    if order_type == "MARKET":
        response = OrderService.place_market_order(
            symbol,
            side,
            quantity,
        )

    else:
        response = OrderService.place_limit_order(
            symbol,
            side,
            quantity,
            price,
        )

    print("Order Successful\n")

    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Avg Price     : {response.get('avgPrice')}")


if __name__ == "__main__":
    main()