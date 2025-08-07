# At the top of the file
import sqlite3
from datetime import datetime

DB_NAME = "trading_system.db"

def log_error_to_db(module_name, error_message, stack_trace=""):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    timestamp = datetime.now().isoformat()
    cursor.execute("""
        INSERT INTO error_log (timestamp, module_name, error_message, stack_trace)
        VALUES (?, ?, ?, ?)
    """, (timestamp, module_name, str(error_message), str(stack_trace)))
    conn.commit()
    conn.close()

# Inside the get_price_history function
try:
    # ... (existing request logic) ...
    response.raise_for_status()
    data = response.json()
    df = pd.DataFrame(data['candles'])
    
    # --- DB WRITING LOGIC ---
    conn = sqlite3.connect(DB_NAME)
    # Convert datetime to unix timestamp for DB
    df['datetime_unix'] = (df['datetime'] / 1000).astype(int)
    # Prepare data for insertion
    records_to_insert = [
        (symbol, frequency_type, row['datetime_unix'], row['open'], row['high'], row['low'], row['close'], row['volume'])
        for index, row in df.iterrows()
    ]
    # Use INSERT OR IGNORE to prevent duplicate entries for the same timestamp
    conn.executemany("""
        INSERT OR IGNORE INTO price_data (symbol, timeframe, datetime, open, high, low, close, volume)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, records_to_insert)
    conn.commit()
    conn.close()
    print(f"Successfully inserted/updated {len(records_to_insert)} records.")
    
except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
    log_error_to_db("data_fetcher.py", e, traceback.format_exc()) # <-- NEW ERROR LOGGING
    return None