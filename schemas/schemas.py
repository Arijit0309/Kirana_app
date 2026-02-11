from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# --- UDHAR (CREDIT) SCHEMAS ---

# This is the base data needed for any Udhar action
class UdharBase(BaseModel):
    customer_name: str
    amount: float

# This is what we expect when someone ADDS a new Udhar entry
class UdharCreate(UdharBase):
    pass 

# This is what the API sends BACK to the user (includes the ID and Time)
class Udhar(UdharBase):
    id: int
    timestamp: datetime

    class Config:
        # This allows Pydantic to read data from SQLAlchemy models
        from_attributes = True 


# --- STOCK (INVENTORY) SCHEMAS ---

class StockBase(BaseModel):
    item_name: str
    quantity: int
    price_per_unit: Optional[float] = 0.0

class StockCreate(StockBase):
    pass

class Stock(StockBase):
    id: int

    class Config:
        from_attributes = True