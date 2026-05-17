# BI Dashboard Demo

A web application demo that displays BI platform charts via API (no iframe).

- **Backend**: FastAPI (Python) — simulates a BI platform's data API
- **Frontend**: Next.js + Recharts + Tailwind CSS

## Quick Start

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
python main.py
```

Backend runs on http://localhost:8000

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on http://localhost:3000

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/charts` | List all available charts |
| `GET /api/charts/{id}/data` | Fetch data for a specific chart |
| `GET /api/health` | Health check |

## Charts Included

- **KPI Summary** — Revenue, users, avg order value, churn rate
- **Revenue Trend** — Line chart, 12 months
- **Sales by Region** — Bar chart, 5 regions
- **Category Distribution** — Pie chart, 5 categories

## Docs

- [Environment Dependencies](DEPENDENCIES.md)
- [Dataiku Deployment Guide](DATAIKU_DEPLOY.md)
