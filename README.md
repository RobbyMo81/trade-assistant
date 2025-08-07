# Trade Assistant v2.0

![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-in%20development-orange.svg)

A robust, semi-automated trading system designed for disciplined, emotion-free signal generation. This system leverages the thinkorswim API to fetch market data and applies a configurable rules-based strategy to produce actionable trading alerts.

## 📘 Core Philosophy

The primary goal of this project is to enforce trading discipline by separating the analytical process from the emotional act of trade execution. It achieves this by automating the entire analysis pipeline, from data collection to signal generation, presenting the user with a final, objective `LONG`, `SHORT`, or `HOLD` signal.

The system is architected for **traceability, scalability, and maintainability**, using a modular design and a centralized database backend.

## 🏛️ System Architecture

The application is composed of three distinct operational areas, ensuring a clean separation of concerns.

![System Architecture Diagram](URL_TO_YOUR_HOSTED_DIAGRAM_IMAGE_OR_LEAVE_AS_IS_IF_USING_GITHUB_MERMAID)
*(This diagram is generated from the Mermaid syntax within `docs/architecture.md`)*

1.  **Core Signal Pipeline (`run_engine.py`):** An automated sequence that fetches market data, calculates technical indicators, and evaluates them against a user-defined strategy to generate signals and logs.
2.  **System Maintenance (`data_manager.py`):** A standalone, scheduled script that manages the data lifecycle, archiving historical data for backtesting and pruning transient logs.
3.  **Analysis & Validation:** A suite of user-initiated tools for interacting with and evaluating the system:
    *   **`analyst_bot.py`:** An interactive command-line assistant for querying system status, performance, and errors using natural language.
    *   **`backtester.py`:** A powerful script for running a strategy against historical data to produce quantitative performance reports.

## ✨ Features

-   **Modular Design:** Each component (data fetching, signal calculation, strategy logic) is an independent module, making the system easy to update and debug.
-   **Centralized SQLite Backend:** All data—prices, indicators, signals, and logs—is stored in a robust `trading_system.db`, enabling complex queries and ensuring data integrity.
-   **Configurable Strategy Engine:** Trading rules are defined in an external `rules.json` file, allowing for strategy changes without altering a single line of code.
-   **Data Lifecycle Management:** An automated hot/cold archiving process keeps the operational database fast while preserving a complete historical dataset for model training and backtesting.
-   **Interactive Analyst Bot:** Query the system's state, review past signals, or check for errors with a simple conversational interface.
-   **Formal Backtesting:** Validate strategy performance against years of historical data before deploying it live.
-   **Standardized Error Logging:** All modules log errors to a centralized `error_log` table in the database for easy diagnosis.

## 🚀 Getting Started

### Prerequisites

-   Python 3.9+
-   A thinkorswim Developer Account with an approved API Key.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/your-repo-name.git
    cd your-repo-name
    ```

2.  **Set up the Python virtual environment:**
    ```bash
    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure your API Key:**
    Create a `.env` file in the root directory and add your thinkorswim API Key:
    ```
    TOS_API_KEY="YOUR_API_KEY_HERE"
    ```
    *(The application code must be updated to read from this `.env` file for enhanced security)*

5.  **Initialize the Database:**
    Run the one-time setup script to create the `trading_system.db` file and all necessary tables.
    ```bash
    python database_setup.py
    ```

### Usage

1.  **Run the Core Pipeline:**
    To execute a full data-to-signal run, use the main orchestrator script.
    ```bash
    python run_engine.py
    ```

2.  **Interact with the Analyst Bot:**
    To analyze the system's data, start the bot.
    ```bash
    python analyst_bot.py
    ```

3.  **Perform Maintenance:**
    To run the data archiving and cleanup process (ideally, this is automated via a cron job or Task Scheduler).
    ```bash
    python data_manager.py
    ```

##  Roadmap

-   [ ] **Phase 1: Foundation:** Implement database schema and refactor core pipeline modules for DB I/O.
-   [ ] **Phase 2: Analysis Tools:** Develop the `analyst_bot.py` and `backtester.py` modules.
-   [ ] **Phase 3: Maintenance:** Implement the `data_manager.py` for automated archiving.
-   [ ] **Phase 4: LLM Integration:** Refine the Analyst Bot with a proper LLM (e.g., Google's Gemini) for more advanced natural language processing.
-   [ ] **Phase 5: Alerting:** Integrate a push notification service (e.g., Pushbullet, email) for real-time signal alerts.

## ⚖️ License

This project is licensed under the MIT License - see the `LICENSE` file for details.# Trade Assistant

Main project documentation. See docs/ for more details.
