# Environment Dependencies

## Overview

| Component | Runtime | Version |
|-----------|---------|---------|
| Backend   | Python  | 3.12+   |
| Frontend  | Node.js | 24.x    |
| Package Manager | npm | 11.x |

---

## Backend (FastAPI)

Install from `backend/requirements.txt`:

```
fastapi==0.115.6
uvicorn[standard]==0.34.0
```

### Install

```bash
cd backend
pip install -r requirements.txt
```

### Verify

```bash
python -c "import fastapi; print(fastapi.__version__)"
```

---

## Frontend (Next.js)

Dependencies are defined in `frontend/package.json`. Key packages:

| Package | Version | Purpose |
|---------|---------|---------|
| next | 16.x | React framework |
| react | 19.x | UI library |
| react-dom | 19.x | React DOM renderer |
| recharts | 2.x | Chart components |
| tailwindcss | 4.x | CSS utility framework |
| typescript | 5.x | Type safety |

### Install

```bash
cd frontend
npm install
```

### Verify

```bash
npx next --version
```

---

## Local Development Ports

| Service  | Port | URL                     |
|----------|------|-------------------------|
| Backend  | 8000 | http://localhost:8000   |
| Frontend | 3000 | http://localhost:3000   |

The frontend proxies API requests to the backend via `NEXT_PUBLIC_API_URL` environment variable (defaults to `http://localhost:8000`).
