from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from schemas import schemas
from services import udhar_service
# --- ADD THIS NEW IMPORT ---
from bot import intent_handler 

router = APIRouter(prefix="/chat", tags=["Chatbot"])

# 1. Your existing manual entry route
@router.post("/udhar")
def add_udhar_entry(data: schemas.UdharCreate, db: Session = Depends(get_db)):
    result = udhar_service.create_udhar(db=db, udhar_data=data)
    return {"message": "Udhar recorded!", "data": result}

# 2. THE NEW CHATBOT ROUTE (Add this now)
@router.post("/send")
def chat_with_bot(message: str, db: Session = Depends(get_db)):
    # This calls the "Manager" we built in intent_handler.py
    response_text = intent_handler.handle_chat_message(db, message)
    return {"reply": response_text}