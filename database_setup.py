# ===================================================
# Module: Database Setup
# File: database_setup.py
# Purpose: One-time script to initialize the SQLite DB and tables.
# ===================================================
import sqlite3

DB_NAME = "trading_system.db"

def create_connection(db_file):
    """Create a database connection to a SQLite database."""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"SQLite DB connection successful to {db_file}")
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_table(conn, create_table_sql):
    """Create a table from the create_table_sql statement."""
    try:
        c = conn.cursor()
        c.execute(create_table_sql)
        print(f"Table created successfully: {create_table_sql.split('(')[0].split()[-1]}")
    except sqlite3.Error as e:
        print(e)

def setup_database():
    """Main function to create DB and all tables."""
    
    sql_create_price_data_table = """
    CREATE TABLE IF NOT EXISTS price_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        symbol TEXT NOT NULL,
        timeframe TEXT NOT NULL,
        datetime INTEGER UNIQUE NOT NULL, -- Storing as Unix timestamp for efficiency
        open REAL NOT NULL,
        high REAL NOT NULL,
        low REAL NOT NULL,
        close REAL NOT NULL,
        volume INTEGER NOT NULL,
        ema_20 REAL,
        ema_50 REAL,
        -- Add other indicators here as they are developed
        rsi_14 REAL
    );"""

    sql_create_system_log_table = """
    CREATE TABLE IF NOT EXISTS system_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        module TEXT NOT NULL,
        log_level TEXT NOT NULL, -- e.g., INFO, WARNING, SIGNAL
        message TEXT NOT NULL
    );"""

    sql_create_error_log_table = """
    CREATE TABLE IF NOT EXISTS error_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        module_name TEXT NOT NULL,
        error_message TEXT NOT NULL,
        stack_trace TEXT
    );"""

    sql_create_chatbot_log_table = """
    CREATE TABLE IF NOT EXISTS chatbot_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        user_query TEXT NOT NULL,
        bot_response TEXT,
        is_corrected BOOLEAN DEFAULT FALSE,
        correction_notes TEXT
    );"""

    # Create database connection
    conn = create_connection(DB_NAME)

    # Create tables
    if conn is not None:
        create_table(conn, sql_create_price_data_table)
        create_table(conn, sql_create_system_log_table)
        create_table(conn, sql_create_error_log_table)
        create_table(conn, sql_create_chatbot_log_table)
        
        # We can also create a separate archive DB file if we want
        # For simplicity, we can start with an archive table in the same DB
        # and migrate to a separate file later if needed.
        print("\nNote: A separate 'archive.db' can be created by the data_manager later.")
        
        conn.close()
    else:
        print("Error! cannot create the database connection.")

if __name__ == '__main__':
    setup_database()