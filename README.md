# Binance Futures Testnet Trading Bot

A production-ready, modular Python CLI application designed to place MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M) platform. This project was developed as part of the backend developer assignment.

---

## 🛠️ Project Architecture

The project follows a strict layered architecture to separate concerns and ensure maintainability:
* `cli.py`: The entry point that parses command-line arguments using `argparse` and triggers validations.
* `bot/client.py`: Handles environment variable extraction and securely initializes the Binance client instance for the testnet environment.
* `bot/orders.py`: Contains the core logic for executing long/short transactions on both MARKET and LIMIT mechanisms, incorporating standard logging protocols.

---

## ⚙️ Setup Instructions

### 1. Environment Setup
Clone or extract the project directory to your local system, then install the required functional dependencies using pip:
```bash
pip install -r requirements.txt