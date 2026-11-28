# 💷 Billing Engine — Backend-Only Usage-Based Billing Microservice

![Last Commit](https://img.shields.io/github/last-commit/reory/billing_engine?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/billing_engine?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)
![Uvicorn](https://img.shields.io/badge/uvicorn-2094f3?style=for-the-badge&logo=uvicorn&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![RQ](https://img.shields.io/badge/RQ-FF0000?style=for-the-badge&logo=python&logoColor=white)
![Swagger](https://img.shields.io/badge/Swagger_UI-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)

A lightweight, modular, backend-only billing engine built with FastAPI, SQLAlchemy, and a clean service-layer architecture.

It ingests usage events, aggregates them, applies pricing rules, and generates invoices without requiring a frontend application. The project is designed to demonstrate core backend engineering concepts, including API development, background processing, database modelling, testing, and service-oriented architecture.

---

## 📑 Table of Contents

- [Features](#-features)
- [Screenshots](#-screenshots)
- [Architecture](#️-architecture)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [API Endpoints](#-api-endpoints)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Database Models](#-database-models)
- [Running Tests](#-running-tests)
- [Roadmap Features](#️-roadmap-features)

---

## 🎯 Why This Project Exists

Many SaaS platforms charge customers based on usage, such as API requests, storage, or workflow executions.

This project explores the backend architecture behind usage-based billing, including event ingestion, aggregation, pricing, invoice generation, and background job processing.

---

## ✨ Features

- Record usage events (API calls, storage consumption, workflow executions, etc.)
- Aggregate raw events into daily usage summaries
- Preview invoices before billing periods end
- Generate invoice records from aggregated usage
- Configurable per-unit pricing engine
- Background job processing using Redis and RQ
- Clean service-layer architecture
- REST API with automatic Swagger documentation
- Property-based testing with Hypothesis
- SQLite database for simple local development

---

## 📸 Screenshots

### Swagger API Documentation

The API is automatically documented using Swagger UI, allowing endpoints to be explored and tested directly from the browser.

![Swagger Overview](screenshots/swagger_overview.png)

### Recording Usage Events

A usage event is submitted through the API and stored in the database for later aggregation and billing.

![Usage Event](screenshots/usage_event.png)

### Invoice Preview

After usage has been aggregated, the billing engine can calculate estimated charges before generating a final invoice.

In this example, 500 API calls at £0.01 per call results in an estimated charge of £5.00.

![Invoice Preview](screenshots/invoice_preview.png)

---

## 🏗️ Architecture

The project follows a layered architecture to keep responsibilities separated and maintainable.

```text
Client Request
      │
      ▼
    Router
      │
      ▼
    Service
      │
      ▼
 Database Model
      │
      ▼
    SQLite
```

Background aggregation is handled separately:

```text
Scheduler
    │
    ▼
Redis Queue
    │
    ▼
RQ Worker
    │
    ▼
Aggregation Job
    │
    ▼
Aggregated Usage
```

This keeps API endpoints lightweight while business logic remains isolated within the service layer.

---

## 📁 Project Structure

```plaintext
billing_engine/
│
├── app/
│   ├── jobs/
│   │   └── aggregate_job.py
│   │
│   ├── routers/
│   │   ├── aggregator.py
│   │   ├── invoice.py
│   │   └── usage.py
│   │
│   ├── services/
│   │   ├── aggregator_service.py
│   │   ├── invoice_service.py
│   │   └── usage_service.py
│   │
│   ├── __init__.py
│   ├── aggregator.py
│   ├── database.py
│   ├── deps.py
│   ├── models.py
│   ├── pricing.py
│   └── schemas.py
│
├── tests/
│   ├── conftest.py
│   ├── test_aggregator.py
│   ├── test_api.py
│   ├── test_invoice.py
│   ├── test_invoice_hypothesis.py
│   └── test_usage.py
│
├── main.py
├── scheduler.py
├── worker.py
├── uv.lock
├── pyproject.toml
├── pytest.ini
├── CONTRIBUTING.md
├── LICENSE.md
└── README.md
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/reory/billing_engine.git
cd billing_engine
```

### Create the virtual environment

```bash
uv venv
```
- Activate it:

### Linux/macOS:
```bash
source .venv/bin/activate
```

### Windows:
```bash
.venv\Scripts\activate
```

### Install dependencies
```bash
uv sync
```

- Or install development dependencies as well:

```bash
uv sync --all-groups
```

### Start the FastAPI application

```bash
uv run uvicorn main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

### Background Processing (Optional)


The API can run independently using FastAPI, SQLAlchemy, and SQLite.

Redis is only required when using background processing features such as:

- RQ workers
- Scheduled aggregation jobs
- Asynchronous task execution

⚠️ **Ensure Redis is running before starting the worker or scheduler.**

### Start the background worker

Open a new terminal:

```bash
uv run rq worker
```

### Start the scheduler (optional)

Open another terminal:

```bash
uv run python scheduler.py
```

The scheduler automatically triggers daily aggregation jobs.

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|-----------|----------|-------------|
| `/usage/` | POST | Record a usage event |
| `/aggregate/run` | POST | Execute manual aggregation |
| `/invoice/preview/{customer_id}` | GET | Preview current invoice |
| `/invoice/{customer_id}` | POST | Generate invoice |

### Example Usage Event

```json
{
  "customer_id": "cust_123",
  "metric": "api_calls",
  "units": 500
}
```

---

## 🧠 How It Works

### Usage Ingestion

Raw usage events are stored exactly as they occur.

Each event contains:

- Customer ID
- Metric
- Units
- Timestamp

This keeps ingestion simple, fast, and append-only.

### Aggregation

A background process:

1. Retrieves raw events
2. Groups events by customer and metric
3. Sums total units
4. Stores aggregated usage records

This significantly reduces invoice-generation workload.

### Pricing Engine

The pricing engine applies configurable per-unit rates:

```python
PRICING_RULES = {
    "api_calls": 0.01,
    "storage_gb": 0.40,
    "workflows": 0.05,
}
```

The pricing layer can be extended to support:

- Tiered pricing
- Free usage allowances
- Customer-specific pricing
- Promotional discounts

### Invoice Preview

The preview endpoint:

- Reads aggregated usage
- Calculates estimated charges
- Returns current billing information
- Performs no database writes

### Invoice Generation

The invoice service:

- Reads aggregated usage
- Calculates final charges
- Creates an invoice record
- Stores it in the database

---

## 📦 Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- Redis
- RQ (Redis Queue)
- Pydantic
- Uvicorn
- Pytest
- Hypothesis

---

## 🧱 Database Models

### UsageEvent

Stores raw usage data.

| Field | Description |
|---------|-------------|
| customer_id | Customer identifier |
| metric | Billing metric |
| units | Amount consumed |
| timestamp | Event timestamp |

### Aggregated Usage

Stores grouped daily usage totals.

| Field | Description |
|---------|-------------|
| customer_id | Customer identifier |
| metric | Billing metric |
| total_units | Aggregated units |
| period_start | Aggregation start |
| period_end | Aggregation end |

### Invoice

Stores generated invoice records.

| Field | Description |
|---------|-------------|
| customer_id | Customer identifier |
| amount | Invoice total |
| period_start | Billing period start |
| period_end | Billing period end |
| created_at | Creation timestamp |

---

## 🧪 Running Tests

Run the full test suite:
> Tests are executed via `python -m pytest` to ensure the correct
> project import path is used.

```bash
uv run python -m pytest
```

Run tests with coverage:

```bash
uv run python -m pytest --cov=app --cov-report=term-missing
```

### Test Coverage Includes

- Unit tests
- API endpoint tests
- Aggregation tests
- Invoice generation tests
- End-to-end workflow tests
- Property-based tests using Hypothesis

Property-based testing validates billing invariants across thousands of generated inputs, helping ensure pricing and invoice calculations remain reliable.

---

## 🛣️ Roadmap Features

- [ ] Automated scheduled billing cycles
- [ ] Invoice export (PDF/CSV)
- [ ] Customer-specific pricing rules
- [ ] Free usage allowances
- [ ] Tiered pricing models
- [ ] Docker deployment
- [ ] PostgreSQL support
- [ ] Authentication and API keys
- [ ] Metrics and observability

---

**Roy Peters** 😁

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Roy%20Peters-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/roy-p-74980b382/)