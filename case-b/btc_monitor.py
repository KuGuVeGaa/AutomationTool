import requests
import time
from datetime import datetime
import os
import json

API_URL = "https://api.binance.com/api/v3/avgPrice"
ES_URL = "http://es-loadbalancer:80/btc-prices/_doc" 
SYMBOL = "BTCUSDT"
INTERVAL_SECONDS = 300
LOG_FILE = "price_log.txt"

def get_btc_price():
    try:
        response = requests.get(API_URL, params={"symbol": SYMBOL}, timeout=10)
        response.raise_for_status()
        data = response.json()
        return float(data["price"])
    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch price: {e}")
        return None

def send_to_elasticsearch(price, change, direction):
    """
    Sends the price data to Elasticsearch index 'btc-prices'
    """
    try:
        timestamp = datetime.now().isoformat()
        payload = {
            "timestamp": timestamp,
            "symbol": SYMBOL,
            "price": price,
            "change": change,
            "direction": direction
        }
        headers = {'Content-Type': 'application/json'}
        response = requests.post(ES_URL, data=json.dumps(payload), headers=headers, timeout=5)
        
        if response.status_code in [200, 201]:
            print(f"[INFO] Data sent to Elasticsearch successfully. Index: btc-prices")
        else:
            print(f"[WARNING] Failed to send to ES: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[ERROR] Elasticsearch connection failed: {e}")
        print(f"[HINT] Is the 'elasticsearch-global-net' network connected?")

def log_result(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}"
    
    print(log_entry)
    
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry + "\n")

def main():
    print(f"Starting BTC Monitor for {SYMBOL}...")
    print(f"Data will be logged to {LOG_FILE} and sent to Elasticsearch at {ES_URL}")
    print(f"Interval: {INTERVAL_SECONDS} seconds")
    
    previous_price = None
    
    time.sleep(5) 

    while True:
        try:
            current_price = get_btc_price()
            
            if current_price is None:
                log_result("Failed to get price from Binance API")
            
            elif previous_price is None:
                log_msg = f"Initial price: ${current_price:,.2f}"
                log_result(log_msg)
                
                send_to_elasticsearch(current_price, 0.0, "INITIAL")
                
                previous_price = current_price
            
            else:
                change = current_price - previous_price
                change_percent = (change / previous_price) * 100
                
                if change > 0:
                    direction = "INCREASED ▲"
                elif change < 0:
                    direction = "DECREASED ▼"
                else:
                    direction = "UNCHANGED ─"
                
                log_msg = f"BTCUSDT: ${current_price:,.2f} | {direction} | Change: ${change:+,.2f} ({change_percent:+.2f}%)"
                log_result(log_msg)
                
                send_to_elasticsearch(current_price, change, direction)
                
                previous_price = current_price
            
        except Exception as e:
            log_result(f"Unexpected error: {e}")
            
        time.sleep(INTERVAL_SECONDS)

if __name__ == "__main__":
    main()
