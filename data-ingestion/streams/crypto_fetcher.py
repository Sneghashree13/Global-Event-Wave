import requests
import json
import pandas as pd
from datetime import datetime
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CryptoFetcher:
    def __init__(self):
        self.base_url = 'https://api.coingecko.com/api/v3'
        
    def fetch_top_cryptos(self, limit=10):
        """Fetch top cryptocurrencies by market cap"""
        try:
            url = f"{self.base_url}/coins/markets"
            params = {
                'vs_currency': 'usd',
                'order': 'market_cap_desc',
                'per_page': limit,
                'page': 1,
                'sparkline': False
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            # Extract relevant fields
            crypto_data = []
            for coin in data:
                crypto_data.append({
                    'timestamp': datetime.now().isoformat(),
                    'coin_id': coin['id'],
                    'symbol': coin['symbol'].upper(),
                    'name': coin['name'],
                    'current_price': coin['current_price'],
                    'market_cap': coin['market_cap'],
                    'market_cap_rank': coin['market_cap_rank'],
                    'price_change_24h': coin['price_change_24h'],
                    'price_change_percentage_24h': coin['price_change_percentage_24h'],
                    'total_volume': coin['total_volume']
                })
            
            return crypto_data
            
        except Exception as e:
            print(f"Error fetching crypto data: {e}")
            return None
    
    def save_to_csv(self, data, filename=None):
        """Save data to CSV file"""
        if not data:
            print("No data to save!")
            return
        
        df = pd.DataFrame(data)
        
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"crypto_prices_{timestamp}.csv"
        
        filepath = os.path.join('data', 'raw', filename)
        
        # Create directory if it doesn't exist
        os.makedirs('data/raw', exist_ok=True)
        
        df.to_csv(filepath, index=False)
        print(f"✅ Data saved to: {filepath}")
        return filepath
    
    def display_data(self, data):
        """Display data in a readable format"""
        if not data:
            print("No data to display!")
            return
        
        df = pd.DataFrame(data)
        print("\n" + "="*80)
        print("🪙 LIVE CRYPTOCURRENCY PRICES")
        print("="*80)
        print(df[['symbol', 'name', 'current_price', 'price_change_percentage_24h', 'market_cap_rank']].to_string(index=False))
        print("="*80 + "\n")

if __name__ == "__main__":
    print("🚀 Starting Crypto Fetcher...\n")
    
    fetcher = CryptoFetcher()
    
    # Fetch data
    print("📡 Fetching live crypto prices...")
    crypto_data = fetcher.fetch_top_cryptos(limit=10)
    
    if crypto_data:
        # Display data
        fetcher.display_data(crypto_data)
        
        # Save to CSV
        fetcher.save_to_csv(crypto_data)
        
        print("✅ Success! Your first data stream is working!\n")
    else:
        print("❌ Failed to fetch data. Check your internet connection.")