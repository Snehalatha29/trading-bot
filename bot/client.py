import requests

class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def place_order(self, payload: dict):
        """
        Mocked order placement.
        Structure matches Binance Futures Testnet API.
        """
        # Simulated response
        return {
            "symbol": payload["symbol"],
            "orderId": 123456,
            "status": "FILLED",
            "type": payload["type"],
            "side": payload["side"],
            "executedQty": payload["quantity"],
            "avgPrice": payload.get("price", "MARKET_PRICE")
        }
