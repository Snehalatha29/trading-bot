import logging
from bot.client import BinanceFuturesClient

class OrderService:
    def __init__(self):
        self.client = BinanceFuturesClient()

    def create_order(self, symbol, side, order_type, quantity, price=None):
        payload = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if price:
            payload["price"] = price

        logging.info(f"Order Request: {payload}")
        response = self.client.place_order(payload)
        logging.info(f"Order Response: {response}")

        return response
