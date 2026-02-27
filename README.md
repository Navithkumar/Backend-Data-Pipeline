# Backend Data Pipeline Assessment

## Overview

This project implements a small data pipeline composed of three Docker services:

* **Flask Mock Server** – serves customer data from a JSON file
* **FastAPI Pipeline Service** – ingests data from Flask and stores it in PostgreSQL
* **PostgreSQL** – persistent data storage

Data flow:

Flask (JSON) → FastAPI (Ingest) → PostgreSQL → API responses

---

## Tech Stack

* Python 3.10+
* Flask
* FastAPI
* SQLAlchemy
* PostgreSQL 15
* Docker & Docker Compose

---

## Project Structure

```
project-root/
│
├── docker-compose.yml
│
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
│
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── Dockerfile
    └── requirements.txt
```

---

## Prerequisites

* Docker Desktop running
* Docker Compose available

Verify:

```
docker --version
docker compose version
```

---

## How to Start the Project

From the project root:

```
docker compose up --build
```

This will start:

* PostgreSQL on port **5432**
* Flask mock server on **5000**
* FastAPI pipeline on **8000**

---

## Service Endpoints

---

### Flask Mock Server (Port 5000)

#### Health Check

```
GET /api/health
```

Response

```
{
  "status": "ok"
}
```

---

#### Get Customers (Paginated)

```
GET /api/customers?page=1&limit=10
```

Response

```
{
  "data": [...],
  "total": 20,
  "page": 1,
  "limit": 10
}
```

Body: none
Uses query parameters.

---

#### Get Single Customer

```
GET /api/customers/{customer_id}
```

Example

```
GET /api/customers/c1
```

Returns one customer or 404.

Body: none

---

### FastAPI Pipeline Service (Port 8000)

---

#### Ingest Data

Fetches all customers from Flask and upserts into PostgreSQL.

```
POST /api/ingest
```

Body: none

Response

```
{
  "status": "success",
  "records_processed": 20
}
```

---

#### Get Customers From Database

```
GET /api/customers?page=1&limit=10
```

Returns paginated customers from PostgreSQL.

Body: none

---

#### Get Single Customer From Database

```
GET /api/customers/{customer_id}
```

Example

```
GET /api/customers/c1
```

Returns one customer or 404.

Body: none

---

## Typical Usage Flow

1. Ensure services are running

```
docker compose up
```

2. Verify Flask mock server

```
GET http://localhost:5000/api/customers?page=1&limit=5
```

3. Ingest data into database

```
POST http://localhost:8000/api/ingest
```

4. Query customers from FastAPI

```
GET http://localhost:8000/api/customers?page=1&limit=5
```

---

## Database

PostgreSQL container configuration:

* User: postgres
* Password: password
* Database: customer_db

Connection string used internally:

```
postgresql://postgres:password@postgres:5432/customer_db
```

---

## Notes

* Customer data is loaded from a JSON file (not hardcoded)
* Ingestion is idempotent via upsert logic
* Services communicate using Docker network hostnames
* Pagination is supported on both source and database APIs

---

## Stopping the Project

```
docker compose down
```

To remove volumes:

```
docker compose down -v
```

---
