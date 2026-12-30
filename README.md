# Boutique ERP + AI Agent

A full-stack **Boutique ERP** built with **React (Vite + Tailwind CSS)**, **Python (FastAPI + SQLAlchemy)**, **Supabase (PostgreSQL)**, and **LangGraph AI Agents (Groq / Gemini)**.

> [!IMPORTANT]
> **Never commit `.env` to GitHub.** Your `.gitignore` is already configured to ignore `.env`, `backend/.venv/`, and `frontend/node_modules/`.

---

## 1. How the Flow Works

```text
React Frontend (Vercel / localhost:5173)
   │  REST API (/api/*)
   ▼
FastAPI Backend (Render / localhost:8000)
   ├──► API Routes (routes_*.py) ──► Services (order_service, stock_service, ...)
   │                                        │
   └──► AI Agent (graph.py + 14 Tools) ─────┘──► Supabase PostgreSQL
```

- **Shared Business Logic:** Both the React UI and the AI Agent call the same `backend/app/services/` functions so stock updates, GST calculations, and validations never duplicate.
- **AI Agent Capabilities:** Create/cancel orders, check low stock, manage suppliers/POs/returns/customers, and answer database questions using read-only SQL (`run_readonly_sql`).

---

## 2. Run Locally

### Prerequisites
- Python 3.12+
- Node.js (LTS)
- A **Supabase** PostgreSQL database URL
- A free **Groq** (`GROQ_API_KEY`) or **Google Gemini** (`GOOGLE_API_KEY`) key

### Step 1: Configure `.env`
In the project root (`boutique-erp/.env`):
```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.YOUR_REF.supabase.co:5432/postgres
LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
CORS_ORIGINS=http://localhost:5173
```
> [!TIP]
> If your database password contains `@`, URL-encode it as `%40` in `DATABASE_URL`.

### Step 2: Start Backend (Terminal 1)
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
.\.venv\Scripts\uvicorn.exe app.main:app --reload
```
- Backend URL: `http://127.0.0.1:8000`
- Swagger API Docs: `http://127.0.0.1:8000/docs`
- Run tests: `.\.venv\Scripts\python.exe -m pytest`

### Step 3: Start Frontend (Terminal 2)
```powershell
cd frontend
npm install
npm run dev
```
- Frontend URL: `http://localhost:5173` (automatically proxies `/api` to `http://127.0.0.1:8000`).

---

## 3. Deploy for Free (Step-by-Step)

**Stack:** **Supabase** (DB) + **Render** (Backend) + **Vercel** (Frontend)

### Step 1: Push Code to GitHub
**Why:** Both Render and Vercel deploy directly from your GitHub repository.
```powershell
git add .
git commit -m "Complete Boutique ERP + AI Agent"
git branch -M main
git push -u origin main
```

### Step 2: Deploy Backend on Render
**Why:** Render runs persistent Python/FastAPI servers on the free tier without serverless timeouts.
1. Go to [render.com](https://render.com) → **New +** → **Web Service** → Connect your GitHub repo.
2. Set **Root Directory** to `backend`.
3. **Build Command:** `pip install -r requirements.txt`
4. **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add **Environment Variables**:
   - `DATABASE_URL` = your Supabase URI
   - `LLM_PROVIDER` = `groq`
   - `GROQ_API_KEY` = your Groq key
   - `CORS_ORIGINS` = `http://localhost:5173` *(update this with your Vercel URL after Step 3)*
6. Deploy and copy your Render URL (e.g., `https://boutique-erp-api.onrender.com`).

> [!NOTE]
> Render's free tier sleeps after 15 minutes of inactivity; the first request after sleep takes ~30 seconds to wake up.

### Step 3: Deploy Frontend on Vercel
**Why:** Vercel serves React + Vite builds globally with fast CDN caching.
1. Go to [vercel.com](https://vercel.com) → **Add New Project** → Import your GitHub repo.
2. Set **Root Directory** to `frontend` and **Framework Preset** to `Vite`.
3. Add **Environment Variable**:
   - `VITE_API_URL` = `https://boutique-erp-api.onrender.com/api` *(use your actual Render URL + `/api`)*
4. Click **Deploy** and copy your Vercel URL (e.g., `https://boutique-erp.vercel.app`).

### Step 4: Connect CORS
**Why:** Browsers block API calls from Vercel to Render unless Render explicitly allows the Vercel origin.
1. Go back to **Render → Environment** → update `CORS_ORIGINS` to `https://boutique-erp.vercel.app` (or `https://boutique-erp.vercel.app,http://localhost:5173`).
2. Save — Render will automatically redeploy.

---

## 4. How to Redeploy After Changes
Both **Render** and **Vercel** have auto-deploy enabled:
```powershell
git add .
git commit -m "Describe your change"
git push
```
Pushing to `main` automatically triggers a fresh build and deployment on Render (if `backend/` changed) and Vercel (if `frontend/` changed).
