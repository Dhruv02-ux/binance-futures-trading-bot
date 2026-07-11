import logging
from binance.exceptions import BinanceAPIException

# Logging configuration: Ye 'trading_bot.log' naam ki file banayega aur usme likhega
logging.basicConfig(
    filename='trading_bot.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()
    
    # Terminal ke saath-saath log file me bhi request save hogi
    logging.info(f"Sending Order -> Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}, Price: {price}")
    
    try:
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                timeInForce="GTC",  # Good 'Til Cancelled
                quantity=quantity,
                price=price
            )
            
        logging.info(f"Success Response -> OrderID: {response.get('orderId')}, Status: {response.get('status')}")
        return {"success": True, "data": response}
        
    except BinanceAPIException as e:
        error_msg = f"Binance API Error: {e.message} (Code: {e.code})"
        logging.error(error_msg)
        return {"success": False, "error": error_msg}
    except Exception as e:
        error_msg = f"Unexpected Error: {str(e)}"
        logging.error(error_msg)
        return {"success": False, "error": error_msg}