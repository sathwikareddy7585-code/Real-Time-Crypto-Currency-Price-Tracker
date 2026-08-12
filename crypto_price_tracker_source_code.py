from flask import Flask, render_template, jsonify
import requests
import json
from datetime import datetime
import time

app = Flask(__name__)

# Function to get cryptocurrency data
def get_crypto_data():
    try:
        # Using CoinGecko API to fetch top 10 cryptocurrencies
        response = requests.get('https://api.coingecko.com/api/v3/coins/markets', 
                              params={
                                  'vs_currency': 'usd',
                                  'order': 'market_cap_desc',
                                  'per_page': 10,
                                  'page': 1,
                                  'sparkline': False,
                                  'price_change_percentage': '24h'
                              })
        
        data = response.json()
        crypto_data = []
        
        for coin in data:
            crypto_data.append({
                'name': coin['name'],
                'symbol': coin['symbol'].upper(),
                'price': coin['current_price'],
                'market_cap': coin['market_cap'],
                'price_change_24h': coin['price_change_percentage_24h'],
                'image': coin['image']
            })
        
        return crypto_data
    
    except Exception as e:
        print(f"Error fetching crypto data: {e}")
        return []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_prices')
def get_prices():
    crypto_data = get_crypto_data()
    return jsonify({
        'data': crypto_data,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })

if __name__ == '__main__':
    app.run(debug=True)
