import asyncio
import random
import os
from datetime import datetime

previous_prices = {}

# Symbols
crypto_symbols = ["BTC", "ETH", "DOGE", "ADA", "SOL"]
stock_symbols = ["AAPL", "TSLA", "MSFT", "AMZN"]
option_symbols = ["AAPL220621C00150000", "TSLA220621P00200000"]
commodity_symbols = ["GOLD", "OIL", "SILVER"]

def clear_console():
        os.system('cls' if os.name == 'nt' else 'clear')

def display_candle(symbol, current_price, previous_price):
        candle = "█"
        price_display = f"{symbol:<12}: ${current_price:8.2f} "

        if current_price > previous_price:
                color = "\033[92m"  # Green
        elif current_price < previous_price:
                color = "\033[91m"  # Red
        else:
                color = "\033[90m"  # Gray

        reset = "\033[0m"
        print(price_display + color + candle + reset)

def simulate_price(symbol, previous_price):
        change = (random.random() - 0.5) * 20
        return round(previous_price + change, 2)

async def display_category(symbols, category_name, base_price_range):
        print(f"+-------------------------+")
        print(f"|     {category_name:<21}|")
        print(f"+-------------------------+")
        
        for symbol in symbols:
                base_price = random.uniform(*base_price_range)
                previous_price = previous_prices.get(symbol, base_price)
                current_price = simulate_price(symbol, previous_price)
                display_candle(symbol, current_price, previous_price)
                previous_prices[symbol] = current_price
        print()

async def fetch_signal():
        try:
                async with aiohttp.ClientSession() as session:
                    async with session.get("http://127.0.0.1:8000/get_signal/") as resp:
                            data = await resp.json()
                            if data.get("symbol") and data.get("action"):
                                    return f"{data['action'].upper()} {data['symbol'].upper()}"
                            return None
        except Exception:
            return None


async def main():
        while True:
                clear_console()
                await display_category(crypto_symbols, "CRYPTOCURRENCIES", (1000, 3000))
                await display_category(stock_symbols, "STOCKS", (100, 300))
                await display_category(option_symbols, "OPTIONS", (1, 20))
                await display_category(commodity_symbols, "COMMODITIES", (50, 2000))

                print("Updated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
                await asyncio.sleep(3)

if __name__ == "__main__":
        try:
                asyncio.run(main())
        except KeyboardInterrupt:
                print("\nExited by user.")


