from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone

load_dotenv()

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def get_form():
    return """
    <html>
    <body>
    <h1>Call API Form</h1>
    <form action="/call" method="post">
        Recipient Phone Number: <input type="text" name="recipient_phone_number" required><br><br>
        Variable 1: <input type="text" name="variable1"><br><br>
        Variable 2: <input type="text" name="variable2"><br><br>
        Variable 3: <input type="text" name="variable3"><br><br>
        <input type="submit" value="Submit">
    </form>
    </body>
    </html>
    """

@app.post("/call")
def call_api(
    recipient_phone_number: str = Form(...),
    variable1: str = Form(""),
    variable2: str = Form(""),
    variable3: str = Form("")
):
    agent_id = os.getenv("AGENT_ID")
    token = os.getenv("TOKEN")
    from_phone_number = os.getenv("FROM_PHONE_NUMBER")
    if not agent_id or not token or not from_phone_number:
        return {"error": "AGENT_ID, TOKEN, or FROM_PHONE_NUMBER not set in environment"}
    
    # Generate scheduled_at: current IST time + 2 minutes
    ist = timezone(timedelta(hours=5, minutes=30))
    current_time = datetime.now(ist)
    scheduled_at = (current_time + timedelta(minutes=2)).isoformat()
    
    payload = {
        "agent_id": agent_id,
        "recipient_phone_number": recipient_phone_number,
        "from_phone_number": from_phone_number,
        "scheduled_at": scheduled_at,
        "user_data": {
            "variable1": variable1,
            "variable2": variable2,
            "variable3": variable3
        }
    }
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    response = requests.post("https://api.bolna.ai/call", json=payload, headers=headers)
    return response.json()