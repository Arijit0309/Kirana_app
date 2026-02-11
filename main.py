from fastapi import FastAPI
from db.database import engine
from models import db_models
from routers import chat  # Your 'Counter' for shop commands

# 1. Create the database tables
db_models.Base.metadata.create_all(bind=engine)

# 2. Initialize the App
app = FastAPI(title="Kirana Chatbot API")

# 3. Include Routers (Connect your folders to the app)
app.include_router(chat.router)

@app.get("/")
def root():
    return {
        "status": "Online", 
        "database": "Connected",
        "message": "Kirana Backend Running 🚀"
    }# This connects the /chat route to your app