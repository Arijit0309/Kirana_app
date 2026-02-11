from sqlalchemy.orm import Session
from models import db_models
from schemas import schemas

# Function to add or update stock
def update_stock(db: Session, stock_data: schemas.StockCreate):
    # Check if the item already exists in our shop
    existing_item = db.query(db_models.StockRecord).filter(
        db_models.StockRecord.item_name == stock_data.item_name
    ).first()

    if existing_item:
        # If it exists, just add the new quantity to the old one
        existing_item.quantity += stock_data.quantity
        db.commit()
        db.refresh(existing_item)
        return existing_item
    else:
        # If it's a new item, create a new record
        new_item = db_models.StockRecord(
            item_name=stock_data.item_name,
            quantity=stock_data.quantity,
            price_per_unit=stock_data.price_per_unit
        )
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return new_item

def get_item_stock(db: Session, item: str):
    # Find the record for this specific item
    record = db.query(db_models.StockRecord).filter(
        db_models.StockRecord.item_name == item
    ).first()
    
    return record.quantity if record else 0