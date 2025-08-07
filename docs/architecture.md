graph TD
    subgraph "User / OS Scheduler"
        U[👨‍💻 You / OS Scheduler]
    end

    subgraph "Core Signal Pipeline (Automated Sequence)"
        direction LR
        A[run_engine.py] --> B[data_fetcher.py]
        B --> C[signal_calculator.py]
        C --> D[strategy_engine.py]
    end

    subgraph "Analysis & Validation (User-Initiated)"
        direction TB
        E[analyst_bot.py]
        F[backtester.py]
    end

    subgraph "System Maintenance (Scheduled Task)"
        direction TB
        G[data_manager.py]
    end
    
    subgraph "Data & Configuration"
        DB[(🗃️ trading_system.db)]
        DB_ARCHIVE[(🗃️ archive.db)]
        RULES[📄 rules.json]
    end

    %% --- Data Flows ---
    
    %% Core Pipeline Flows
    U -- "executes" --> A
    B -- "writes price data" --> DB
    C -- "reads prices, writes indicators" --> DB
    D -- "reads indicators & rules, writes logs" --> DB
    RULES -- "is read by" --> D
    
    %% Analysis & Validation Flows
    U -- "interacts with" --> E
    E -- "reads ALL data" --> DB
    E -- "writes chat history" --> DB
    U -- "runs" --> F
    F -- "reads historical rules & data" --> DB_ARCHIVE
    F -- "outputs report" --> U

    %% Maintenance Flows
    U -- "schedules" --> G
    G -- "archives old data" --> DB_ARCHIVE
    G -- "reads & prunes" --> DB
    
    %% Error Logging Flow (common to all pipeline modules)
    B -- "logs errors" --> DB
    C -- "logs errors" --> DB
    D -- "logs errors" --> DB

    %% Style Definitions for Clarity
    classDef corePipeline fill:#E6F3FF,stroke:#00529B,stroke-width:2px;
    classDef analysis fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px;
    classDef maintenance fill:#FFF3E0,stroke:#EF6C00,stroke-width:2px;
    classDef data fill:#F3E5F5,stroke:#6A1B9A,stroke-width:2px;

    class A,B,C,D corePipeline;
    class E,F analysis;
    class G maintenance;
    class DB,DB_ARCHIVE,RULES data;# System Architecture

Mermaid diagram and explanation go here.
