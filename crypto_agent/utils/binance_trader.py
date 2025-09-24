# binance_trader.py

from binance.client import Client
from binance.enums import *
from binance.exceptions import BinanceAPIException, BinanceOrderException

import hmac
import hashlib
import requests
import time

import os
from dotenv import load_dotenv


class BinanceTrader:
    def __init__(self, api_key=None, api_secret=None):
        # Load API keys from environment variables if not provided
        load_dotenv()
        self.api_key = os.getenv('BINANCE_API_KEY')
        self.api_secret = os.getenv('BINANCE_SECRET_KEY')
        self.client = Client(self.api_key, self.api_secret)
    
    def get_balance(self, asset):
        """Check balance for a given asset (e.g., BTC, USDT)"""
        try:
            balance = self.client.get_asset_balance(asset=asset)
            return balance
        except BinanceAPIException as e:
            print(f"API Error: {e}")
            return None
    
    def get_flexible_earn_balance(self, asset):
        """Get Flexible Earn (Simple Earn/Flexible Savings) balance for an asset."""
        BASE_URL = "https://api.binance.com"
        timestamp = int(time.time() * 1000)
        query_string = f"asset={asset}&timestamp={timestamp}"
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        url = f"{BASE_URL}/sapi/v1/simple-earn/flexible/position?{query_string}&signature={signature}"
        headers = {"X-MBX-APIKEY": self.api_key}
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()  # returns a list of flexible savings positions
        else:
            print("API Error:", response.status_code, response.text)
            return None

    def get_current_price(self, symbol):
        """Get current price for symbol (e.g., 'BTCUSDT')"""
        try:
            price_info = self.client.get_symbol_ticker(symbol=symbol)
            return float(price_info['price'])
        except BinanceAPIException as e:
            print(f"API Error: {e}")
            return None

    def buy_market(self, symbol, quantity):
        """Place a market buy order"""
        try:
            order = self.client.create_order(
                symbol=symbol,
                side=SIDE_BUY,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            print(f"Order Error: {e}")
            return None

    def sell_market(self, symbol, quantity):
        """Place a market sell order"""
        try:
            order = self.client.create_order(
                symbol=symbol,
                side=SIDE_SELL,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            print(f"Order Error: {e}")
            return None

    def get_order_status(self, symbol, order_id):
        """Check order status"""
        try:
            status = self.client.get_order(symbol=symbol, orderId=order_id)
            return status
        except BinanceAPIException as e:
            print(f"API Error: {e}")
            return None

    def cancel_order(self, symbol, order_id):
        """Cancel open order by ID"""
        try:
            result = self.client.cancel_order(symbol=symbol, orderId=order_id)
            return result
        except BinanceAPIException as e:
            print(f"API Error: {e}")
            return None
