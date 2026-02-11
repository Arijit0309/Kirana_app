from sqlalchemy.orm import Session
from bot.ai_parser import parse_kirana_message
from services import udhar_service, stock_service
from schemas import schemas
from models import db_models

def handle_chat_message(db: Session, user_message: str):
    # 1. Translate the Hinglish text into data
    parsed = parse_kirana_message(user_message)
    intent = parsed["intent"]
    subject = parsed["subject"]
    value = parsed["value"]
    
    # CASE 1: Add new Udhar (Credit)
    if intent == "add_udhar":
        udhar_input = schemas.UdharCreate(customer_name=subject, amount=value)
        result = udhar_service.create_udhar(db, udhar_input)
        return f"Theek hai! {result.customer_name} ke khaate mein ₹{result.amount} likh diye hain."

    # CASE 2: Check Customer Balance
    if intent == "get_balance":
        balance = udhar_service.get_customer_balance(db, subject)
        if balance > 0:
            return f"{subject} ka kul udhar ₹{balance} hai."
        return f"{subject} ka koi udhar nahi hai."

    # CASE 3: Update Inventory Stock
    if intent == "update_stock":
        stock_input = schemas.StockCreate(item_name=subject, quantity=int(value))
        result = stock_service.update_stock(db, stock_input)
        return f"Stock update! Ab aapke paas {result.quantity} {result.item_name} hain."

    # CASE 4: Check Stock Levels
    if intent == "get_stock":
        quantity = stock_service.get_item_stock(db, subject)
        if quantity > 0:
            return f"Aapke paas abhi {quantity} {subject} bache hain."
        return f"{subject} ka stock khatam ho gaya hai!"

    # DEFAULT: Bot is confused
    return "Samajh nahi aaya. Try: 'Ramesh 200 udhar' or 'Milk kitna stock'"

