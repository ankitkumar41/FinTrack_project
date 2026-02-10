# FinTrack_project
# FinTrack Pro – CLI Finance Manager

FinTrack Pro is a command-line based personal finance management system developed using Python, SQLite, and SQLAlchemy ORM.  
It helps users track daily expenses, manage categories, set monthly budgets, and monitor spending efficiently.

This project is beginner-friendly..

---

## Features

- Add and manage expense categories  
- Record daily expenses  
- Update and delete expenses  
- Set monthly budget limits  
- Check monthly spending against budget  
- Persistent data storage using SQLite  
- Menu-driven CLI interface  

---

## 🛠️ Technologies Used

- Python 3
- SQLite
- SQLAlchemy ORM
- Command Line Interface (CLI)

---

## Project Structure
flowchart TD
    A[Start Program] --> B[Create Database Connection]
    B --> C[Create Tables using ORM]
    C --> D[Display Menu]

    D --> E{User Choice}

    E -->|Add Category| F[Input Category Name]
    F --> G[Save Category to DB]
    G --> D

    E -->|Add Expense| H[Input Expense Details]
    H --> I[Save Expense to DB]
    I --> D

    E -->|Update Expense| J[Find Expense by ID]
    J --> K[Update Expense Data]
    K --> D

    E -->|Delete Expense| L[Find Expense by ID]
    L --> M[Delete Expense from DB]
    M --> D

    E -->|Set Budget| N[Input Month & Limit]
    N --> O[Save Budget to DB]
    O --> D

    E -->|Check Budget| P[Calculate Monthly Spending]
    P --> Q{Exceeds Limit?}
    Q -->|Yes| R[Show Budget Exceeded Alert]
    Q -->|No| S[Show Within Budget]
    R --> D
    S --> D

    E -->|Exit| T[End Program]

