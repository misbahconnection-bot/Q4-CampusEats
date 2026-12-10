# CampusEats Order Status System

## Project Overview
CampusEats is a small FastAPI application that simulates 50 cafeteria orders. It demonstrates two approaches for delivering order status updates: HTTP polling and Server-Sent Events (SSE).

## Order Statuses
- Received
- Cooking
- Ready

The simulator automatically changes order statuses every second.

## Technologies
- Python
- FastAPI
- Uvicorn
- Locust
- Server-Sent Events (SSE)

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Q4-CampusEats
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --host 127.0.0.1 --port 8000
```

## API Endpoints

### Polling
```text
GET /status?order_id=ORD1
```

Returns the current status of an order.

### Server-Sent Events
```text
GET /stream?order_id=ORD1&events=3
```

Streams three status events to the client.

## Run Load Tests

Start Locust:

```bash
locust -f locustfile.py --host http://127.0.0.1:8000
```

Open:

```text
http://localhost:8089
```

Set the environment variable in Windows CMD to select the test variant.

Polling:

```cmd
set VARIANT=polling
```

SSE:

```cmd
set VARIANT=sse
```

Run tests with 50, 100 and 200 users.

## Results

See the `screenshots` folder for Locust test evidence.

Add the actual measured request counts, failures and p95 response times to your final results table.

## Comparison

Polling repeatedly requests the server for order updates. SSE keeps a connection open and sends updates automatically.

The final recommendation should be based on measured performance and status-update delay.
