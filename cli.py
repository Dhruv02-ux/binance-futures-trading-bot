import argparse
import sys
from bot.client import get_binance_client
from bot.orders import place_futures_order

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Bot")
    parser.add_argument("--symbol", required=True, help="e.g., BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required only for LIMIT orders")
    
    args = parser.parse_args()
    
    # Manual validation for strict logic checks
    if args.type == "LIMIT" and (args.price is None or args.price <= 0):
        print("Error: Price is required and must be greater than 0 for LIMIT orders.")
        sys.exit(1)
        
    if args.quantity <= 0:
        print("Error: Quantity must be greater than 0.")
        sys.exit(1)

    try:
        client = get_binance_client()
    except Exception as e:
        print(f"Initialization Error: {e}")
        sys.exit(1)
        
    print("\n--- Sending Order Request ---")
    print(f"{args.side} {args.quantity} {args.symbol} via {args.type}")
    
    result = place_futures_order(client, args.symbol, args.side, args.type, args.quantity, args.price)
    
    print("\n--- Execution Result ---")
    if result["success"]:
        res = result["data"]
        print("Status: SUCCESS")
        print(f"Order ID: {res.get('orderId')}")
        print(f"Order Status: {res.get('status')}")
        print(f"Executed Qty: {res.get('executedQty')}")
        if 'avgPrice' in res:
            print(f"Avg Price: {res.get('avgPrice')}")
    else:
        print("Status: FAILED")
        print(f"Details: {result['error']}")

if __name__ == "__main__":
    main()