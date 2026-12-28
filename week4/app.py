from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Week 4 API Working"}

@app.post("/triage")
def triage(data: dict):
    text = data.get("body","").lower()
    if "refund" in text or "payment" in text:
        return {"category": "billing", "confidence": 0.95, "action": "auto_reply"}
    return {"category": "general", "confidence": 0.4, "action": "escalate_to_human"}
