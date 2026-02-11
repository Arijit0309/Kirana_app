import re

def parse_kirana_message(message: str):
    # 1. Standardize text to lowercase
    message = message.lower()
    
    # 2. Determine the Intent (The "Why")
    if "udhar" in message:
        # Check if they are asking a question
        if "kitna" in message or "check" in message or "hisab" in message:
            intent = "get_balance"
        else:
            intent = "add_udhar"
            
    elif "stock" in message or "add" in message:
        # Check if they are asking about inventory levels
        if "kitna" in message or "check" in message:
            intent = "get_stock"
        else:
            intent = "update_stock"
    else:
        intent = "unknown"

    # 3. Extract Number (Amount or Quantity)
    numbers = re.findall(r'\d+', message)
    # Default to 0.0 if no number is found (useful for checking balance)
    value = float(numbers[0]) if numbers else 0.0

    # 4. Extract Subject (Customer Name or Item Name)
    words = message.split()
    subject = words[0].capitalize() if words else "Unknown"

    return {
        "intent": intent,
        "subject": subject,
        "value": value
    }