# Customer Support Automation (Async Processing)

Backend system that receives customer support messages, processes them asynchronously using a queue, and generates compliant support replies using order context + business rules.

## Tech Stack
- FastAPI (API)
- Celery (background worker)
- Upstash Redis (broker + result backend over TLS)

## Features
- `POST /support/messages` returns immediately: `{ "status": "processing", "message_id": "..." }`
- Celery worker processes message asynchronously:
  - Loads mocked order context
  - Categorizes message: shipping / refund / general
  - Generates response and enforces business rules
- `GET /support/messages/{message_id}` returns:
  - `processing` or final `completed/failed` result

## Business Rules
- No refund promises unless order is explicitly `refund_eligible = true`
- No delivery dates unless `delivery_date` is explicitly available
- Avoid guarantees/commitments

## Project Structure
support-automation/
app/
main.py # FastAPI app bootstrap
api.py # endpoints
celery_app.py # celery config (Upstash TLS)
tasks.py # background task
services/
orders.py # mocked order data
categorizer.py# message categorization
responder.py # reply generation
rules.py # business rule enforcement


## Setup (Windows / Local)

### 1) Create `.env`
Create a file named `.env` in the project root (DO NOT commit it):
```env
APP_NAME=support-automation
ENV=dev
REDIS_URL=rediss://default:<PASSWORD>@<YOUR_UPSTASH_HOST>.upstash.io:6379
RATE_LIMIT_RPS=5


### 2) Install dependencies

Recommended Python: 3.11 or 3.12

python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt

3) Start API
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

4) Start Celery Worker (Windows-safe)
celery -A app.celery_app.celery worker --pool=solo --loglevel=INFO -I app.tasks


Note: Windows uses --pool=solo due to OS multiprocessing limitations. On Linux containers/production, prefork is commonly used.

Example API Requests
Health
curl.exe http://127.0.0.1:8000/health

Create message (POST)

PowerShell:

$body = @{ order_id="ORD123"; customer_message="Where is my order? It's been 5 days." } | ConvertTo-Json
$r = Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/support/messages" -ContentType "application/json" -Body $body
$r


Example response:

{"status":"processing","message_id":"d4dfa6a4-f913-47d4-80c1-91012af16e51"}

Poll result (GET)
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/support/messages/$($r.message_id)"


Example final response:

{
  "message_id": "d4dfa6a4-f913-47d4-80c1-91012af16e51",
  "status": "completed",
  "order_id": "ORD123",
  "category": "shipping",
  "ai_response": "Hello! Thanks for checking in on order ORD123. It’s marked as 'shipped'. You can track it with Delhivery using tracking ID DLV123456789. If the tracking doesn’t update for some time, share what you see and we’ll help investigate.",
  "error": null
}

Mock External Systems

Order system is mocked in app/services/orders.py using an in-memory dictionary.

Fields like delivery_date and refund_eligible drive business-rule-compliant responses.