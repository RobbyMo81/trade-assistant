# ===================================================
# Module 1: Data Ingestion Engine
# File: trade_assistant/data_fetcher.py
# ===================================================

# --- 1. Imports ---
# Import all necessary libraries at the top.
import requests
import pandas as pd
import sqlite3
import os
import traceback
from datetime import datetime

# --- 2. Configuration & Constants ---
# It's good practice to define constants at the top.
# We will use environment variables for the API key for security.
API_KEY = os.getenv("TOS_API_KEY", "YOUR_API_KEY_HERE") # Fallback for now
DB_NAME = "trading_system.db"
SYMBOL = "/NQ"

# --- 3. Utility Functions ---
# Centralized error logging function as planned.
def log_error_to_db(module_name, error_message, stack_trace=""):
    """Logs an error to the error_log table in the database."""
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        timestamp = datetime.now().isoformat()
        cursor.execute("""
            INSERT INTO error_log (timestamp, module_name, error_message, stack_trace)
            VALUES (?, ?, ?, ?)
        """, (timestamp, module_name, str(error_message), str(stack_trace)))
        conn.commit()
        conn.close()
    except Exception as e:
        # If logging to DB fails, print to console as a last resort.
        print(f"CRITICAL: Failed to log error to database. Error: {e}")
        print(f"Original Error in {module_name}: {error_message}")

# --- 4. Core Logic Function ---
def get_price_history(symbol, frequency_type='daily', period_type='year', periods=2):
    """
    Fetches historical price data from the TOS API and saves it to the SQLite database.
    """
    endpoint = f"https://api.tdameritrade.com/v1/marketdata/{symbol}/pricehistory"
    
    params = {
        'apikey': API_KEY,
        'periodType': period_type,
        'period': str(periods),
        'frequencyType': frequency_type,
        'frequency': '1',
        'needExtendedHoursData': 'false'
    }
    
    print(f"Requesting {periods} {period_type}(s) of {frequency_type} data for {symbol}...")
    
    try:
        # --- API Call ---
        response = requests.get(url=endpoint, params=params)
        response.raise_for_status()  # Raises an exception for bad responses (4xx or 5xx)
        
        data = response.json()
        
        if data.get('empty', False):
            print(f"Warning: No data returned for {symbol}.")
            return # Exit the function if no data
            
        # --- Data Processing and Database Insertion ---
        df = pd.DataFrame(data['candles'])
        
        conn = sqlite3.connect(DB_NAME)
        
        # Convert milliseconds to Unix timestamp (integer seconds) for the database
        df['datetime_unix'] = (df['datetime'] / 1000).astype(int)
        
        # Prepare data for insertion
        records_to_insert = [
            (symbol, frequency_type, row['datetime_unix'], row['open'], row['high'], row['low'], row['close'], row['volume'])
            for index, row in df.iterrows()
        ]
        
        # Use INSERT OR IGNORE to prevent errors on duplicate timestamps
        cursor = conn.cursor()
        cursor.executemany("""
            INSERT OR IGNORE INTO price_data (symbol, timeframe, datetime, open, high, low, close, volume)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, records_to_insert)
        
        conn.commit()
        conn.close()
        
        print(f"Successfully inserted/updated {cursor.rowcount} records for {symbol} ({frequency_type}).")

    except requests.exceptions.RequestException as e:
        print(f"!!! ERROR fetching data for {symbol}: {e}")
        # Log the detailed error to our database
        log_error_to_db("data_fetcher.py", e, traceback.format_exc())
    except Exception as e:
        print(f"!!! An unexpected error occurred: {e}")
        log_error_to_db("data_fetcher.py", e, traceback.format_exc())

# --- 5. Main Execution Block ---
# This allows the script to be run directly for testing.
if __name__ == "__main__":
    print("--- Running data_fetcher.py as a standalone script for testing ---")
    
    # Check if the API key is still the default value
    if API_KEY == "YOUR_API_KEY_HERE":
        print("\nWARNING: API key is not set. Please set the TOS_API_KEY environment variable or edit the script.")
    else:
        # Fetch daily data
        get_price_history(
            symbol=SYMBOL,
            frequency_type='daily',
            period_type='year',
            periods=2 
        )
        
        # Here you can add calls for other timeframes like 4-hour if needed in the future
        
    print("--- data_fetcher.py execution complete ---")