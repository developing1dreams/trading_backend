from supabase import create_client, Client
from fastapi import FastAPI, HTTPException
import random
from datetime import datetime
#from dotenv import load_dotenv
#import os

# load_dotenv()


#SUPABASE_URL = os.getenv("SUPABASE_URL")
#SUPABASE_KEY = os.getenv("SUPABASE_SERVICE_KEY")
#print("Loaded URL:", SUPABASE_URL)
#print("Loaded KEY:", SUPABASE_KEY)
#supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


# -------------------------
# Supabase Setup
# -------------------------
SUPABASE_URL = "https://whbtmfeucuqmqfnnrbxc.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndoYnRtZmV1Y3VxbXFmbm5yYnhjIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2ODQ5NDc0OCwiZXhwIjoyMDg0MDcwNzQ4fQ.WgQZcmNJmvLtPTaWIzC73daPl4Dwrk1s2rJGTfKpj_0"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# -------------------------
# FastAPI Setup
# -------------------------
app = FastAPI()

ALLOWED_STOCKS = ["AAPL", "TSLA", "MSFT", "GOOG", "AMZN"]

# -------------------------
# Data Validation
# -------------------------
def clean_trade_data(data: dict) -> dict:
    if data["type"] not in ["BUY", "SELL"]:
        raise HTTPException(status_code=400, detail="Invalid trade type")

    if data["symbol"] not in ALLOWED_STOCKS:
        raise HTTPException(status_code=400, detail="Invalid stock symbol")

    if data["price"] <= 0:
        raise HTTPException(status_code=400, detail="Price must be positive")

    if data["quantity"] < 1:
        raise HTTPException(status_code=400, detail="Quantity must be at least 1")

    if not data.get("timestamp"):
        raise HTTPException(status_code=400, detail="Timestamp missing")

    return data

# -------------------------
# Routes
# -------------------------
@app.get("/")
async def home():
    return {"message": "Trading backend is running"}

@app.get("/buy")
async def buy():
    raw_data = {
        "type": "BUY",
        "symbol": random.choice(ALLOWED_STOCKS),
        "price": round(random.uniform(100, 500), 2),
        "quantity": random.randint(1, 10),
        "timestamp": str(datetime.now())
    }

    clean_data = clean_trade_data(raw_data)

    try:
        # insert must be a list of dictionaries
        supabase.table("trades").insert([clean_data]).execute()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database insert failed: {e}")

    return clean_data

@app.get("/sell")
async def sell():
    raw_data = {
        "type": "SELL",
        "symbol": random.choice(ALLOWED_STOCKS),
        "price": round(random.uniform(100, 500), 2),
        "quantity": random.randint(1, 10),
        "timestamp": str(datetime.now())
    }

    clean_data = clean_trade_data(raw_data)

    try:
        supabase.table("trades").insert([clean_data]).execute()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database insert failed: {e}")

    return clean_data

@app.get("/all")
async def all_data():
    try:
        response = supabase.table("trades").select("*").execute()
        return {"data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch data: {e}")
