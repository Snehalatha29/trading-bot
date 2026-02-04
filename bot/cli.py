import argparse
from bot.orders import OrderService
from bot.validators import validate_order
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", choices=["BUY", "SELL"], required=True)
    parser.add_argument("--type", choices=["MARKET", "LIMIT"], required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()
    validate_order(args.type, args.price)

    service = OrderService()
    order = service.create_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("✅ Order placed successfully")
    print(order)

if __name__ == "__main__":
    main()
