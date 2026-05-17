"""
BI Dashboard API - FastAPI Backend
Simulates BI platform chart data endpoints without iframe.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
import random

app = FastAPI(title="BI Dashboard API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Demo Data ──────────────────────────────────────────────────

random.seed(42)

REGIONS = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East"]
CATEGORIES = ["Electronics", "Clothing", "Home & Garden", "Sports", "Books"]
MONTHS = [
    "2025-06", "2025-07", "2025-08", "2025-09", "2025-10",
    "2025-11", "2025-12", "2026-01", "2026-02", "2026-03",
    "2026-04", "2026-05",
]

# ── Chart Definitions ──────────────────────────────────────────

CHARTS = [
    {
        "id": "revenue-trend",
        "title": "Revenue Trend",
        "type": "line",
        "description": "Monthly revenue over the past 12 months",
    },
    {
        "id": "sales-by-region",
        "title": "Sales by Region",
        "type": "bar",
        "description": "Total sales broken down by geographic region",
    },
    {
        "id": "category-distribution",
        "title": "Category Distribution",
        "type": "pie",
        "description": "Sales proportion by product category",
    },
    {
        "id": "kpi-summary",
        "title": "KPI Summary",
        "type": "kpi",
        "description": "Key performance indicators at a glance",
    },
]


def _generate_revenue_trend():
    base = 50000
    return {
        "chartId": "revenue-trend",
        "chartType": "line",
        "title": "Revenue Trend",
        "xAxis": {"field": "month", "label": "Month"},
        "yAxis": {"field": "revenue", "label": "Revenue (USD)"},
        "data": [
            {"month": m, "revenue": base + (i * 3200) + random.randint(-8000, 8000)}
            for i, m in enumerate(MONTHS)
        ],
    }


def _generate_sales_by_region():
    return {
        "chartId": "sales-by-region",
        "chartType": "bar",
        "title": "Sales by Region",
        "xAxis": {"field": "region", "label": "Region"},
        "yAxis": {"field": "sales", "label": "Sales (USD)"},
        "data": [
            {"region": r, "sales": random.randint(120000, 450000)}
            for r in REGIONS
        ],
    }


def _generate_category_distribution():
    values = [random.randint(80000, 300000) for _ in CATEGORIES]
    total = sum(values)
    return {
        "chartId": "category-distribution",
        "chartType": "pie",
        "title": "Category Distribution",
        "labelField": "category",
        "valueField": "sales",
        "data": [
            {
                "category": c,
                "sales": v,
                "percentage": round(v / total * 100, 1),
            }
            for c, v in zip(CATEGORIES, values)
        ],
    }


def _generate_kpi():
    return {
        "chartId": "kpi-summary",
        "chartType": "kpi",
        "title": "KPI Summary",
        "data": [
            {"label": "Total Revenue", "value": "$2.84M", "trend": "+12.5%", "direction": "up"},
            {"label": "Active Users", "value": "18,420", "trend": "+8.3%", "direction": "up"},
            {"label": "Avg. Order Value", "value": "$154.30", "trend": "+3.2%", "direction": "up"},
            {"label": "Churn Rate", "value": "2.1%", "trend": "-0.5%", "direction": "down"},
        ],
    }


GENERATORS = {
    "revenue-trend": _generate_revenue_trend,
    "sales-by-region": _generate_sales_by_region,
    "category-distribution": _generate_category_distribution,
    "kpi-summary": _generate_kpi,
}

# ── API Endpoints ──────────────────────────────────────────────


@app.get("/api/charts")
def list_charts():
    """List all available charts (simulates BI platform chart catalog)."""
    return {"charts": CHARTS}


@app.get("/api/charts/{chart_id}/data")
def chart_data(chart_id: str):
    """Fetch data for a specific chart, like a BI platform's data API."""
    gen = GENERATORS.get(chart_id)
    if not gen:
        raise HTTPException(status_code=404, detail=f"Chart '{chart_id}' not found")
    return gen()


@app.get("/api/health")
def health():
    return {"status": "ok", "timestamp": datetime.now().isoformat()}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
