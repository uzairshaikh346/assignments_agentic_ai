from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# In-memory database for user balances
users = {
    "user1": {"balance": 1000},
    "user2": {"balance": 500},
    "user3": {"balance": 200},
}

class Transfer(BaseModel):
    from_user_id: str
    to_user_id: str
    amount: float

@app.get("/")
async def read_root():
    return {"message": "Hello, FastAPI!"}

@app.post("/transfer")
async def transfer_money(transfer: Transfer):
    if transfer.from_user_id not in users:
        raise HTTPException(status_code=404, detail="Sender not found")
    if transfer.to_user_id not in users:
        raise HTTPException(status_code=404, detail="Receiver not found")
    if users[transfer.from_user_id]["balance"] < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")
    if transfer.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    users[transfer.from_user_id]["balance"] -= transfer.amount
    users[transfer.to_user_id]["balance"] += transfer.amount

    return {
        "message": "Transfer successful",
        "from_user": {
            "id": transfer.from_user_id,
            "balance": users[transfer.from_user_id]["balance"],
        },
        "to_user": {
            "id": transfer.to_user_id,
            "balance": users[transfer.to_user_id]["balance"],
        },
    }

@app.get("/users")
async def get_users():
    return users

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
