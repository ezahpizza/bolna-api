# Bolna API FastAPI Server

A simple FastAPI server to interact with the Bolna API endpoint.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root with your token, agent ID, and from phone number:
   ```
   TOKEN=your_actual_token
   AGENT_ID=your_actual_agent_id
   FROM_PHONE_NUMBER=your_from_phone_number
   ```

3. Run the server:
   ```
   uvicorn main:app --reload
   ```

4. Open your browser to `http://127.0.0.1:8000/` to access the form.

## Usage

- Fill in the form fields with the recipient phone number and optional variables.
- The from phone number is loaded from the `.env` file.
- The scheduled time is automatically set to the current IST time + 2 minutes.
- Submit the form to make a POST request to the Bolna API.
- The response will be displayed as JSON.

## Notes

- The token, agent ID, and from phone number are loaded from the `.env` file.
- Ensure the `.env` file is not committed to version control.