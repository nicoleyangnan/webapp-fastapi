# Deploy as Dataiku Web App - Step by Step

## Prerequisites

- A running Dataiku DSS instance (version 12+ recommended)
- Admin or "Create web apps" permission on the target project
- The complete source code of this BI Dashboard project

---

## Step 1: Prepare the Code Bundle

Package the entire project into a zip file:

```
bi-dashboard.zip
├── backend/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── next.config.js
│   ├── tsconfig.json
│   └── tailwind.config.js (if present)
```

---

## Step 2: Create a Dataiku Project

1. Log in to your Dataiku DSS instance
2. Click **+ New Project** → **Blank Project**
3. Name it (e.g., `BI-Dashboard`) and click **Create**

---

## Step 3: Create the Backend Web App (FastAPI)

### 3.1 Upload Backend Code

1. In your Dataiku project, go to **Code** → **Webapps**
2. Click **+ New Webapp**
3. Choose **Python / API** as the type
4. Name it `bi-api`
5. In the **Code** tab, select **Python** as the backend engine

### 3.2 Configure the Backend

Under the **Settings** tab of the webapp:

1. **Code env**: Create a new code environment or select an existing one with Python 3.12+
   - If creating new: go to **Administration** → **Code Envs** → **New Python env**
   - Add packages: `fastapi`, `uvicorn`
2. **Source code**: Paste the content of `backend/main.py` into the editor
3. Click **Save** and then **Start** (the play button)

### 3.3 Configure Backend Permissions

1. In the webapp **Settings** → **Permissions**
2. Set **Visibility** to "Visible to all" (or restrict as needed)
3. Note the webapp's **Internal URL** — you'll need this for the frontend

---

## Step 4: Create the Frontend Web App (Next.js)

### 4.1 Upload Frontend Code

1. Go to **Code** → **Webapps** again
2. Click **+ New Webapp**
3. Choose **Static Web App** as the type
4. Name it `bi-frontend`

### 4.2 Build the Next.js Static Export

On your local machine:

```bash
cd frontend

# Set the API URL to the Dataiku backend webapp URL
export NEXT_PUBLIC_API_URL="<DATAKU_BACKEND_URL>"

# Build static export
npx next build
```

> **Important**: Replace `<DATAKU_BACKEND_URL>` with the actual URL of your `bi-api` webapp from Step 3.3.
>
> In Dataiku, this is typically:
> `https://<DSS_HOST>/dss/webapps/<PROJECT_KEY>/bi-api`

After building, the output will be in `frontend/out/`. Upload this entire `out/` directory to the Dataiku static webapp.

### 4.3 Upload to Dataiku

1. In the `bi-frontend` webapp editor
2. Click **Upload** and select the `out/` folder
3. Dataiku will serve the static files
4. Click **Save** and then **Start**

---

## Step 5: Configure CORS (if needed)

If the backend and frontend are on different domains:

1. Edit `backend/main.py`
2. Update the CORS origin to match the frontend URL:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["<DATAKU_FRONTEND_URL>"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

3. Click **Save** and restart the `bi-api` webapp

---

## Step 6: Test the Deployment

1. Open the `bi-frontend` webapp URL in your browser
2. You should see the BI Dashboard with charts loading data from the `bi-api` backend
3. Verify all four widgets render:
   - KPI Summary cards
   - Revenue Trend (line chart)
   - Sales by Region (bar chart)
   - Category Distribution (pie chart)

---

## Step 7 (Optional): Embed in a Dataiku Dashboard

You can embed the webapp inside a Dataiku Dashboard:

1. Go to **Dashboards** in your Dataiku project
2. Create or edit a dashboard
3. Add a **Web Content** tile
4. Paste the `bi-frontend` webapp URL as the embed URL
5. Resize the tile as needed

---

## Troubleshooting

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| Frontend shows "Failed to connect" | Backend not running or wrong URL | Check `bi-api` is started; verify `NEXT_PUBLIC_API_URL` |
| Empty charts but no error | CORS blocked | Update `allow_origins` in `main.py` (Step 5) |
| 404 on chart data | Wrong port/path | Verify the backend webapp's internal URL |
| Build fails on `npx next build` | Missing dependencies | Run `npm install` first |
