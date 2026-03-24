# AliEATS — Setup Guide

## Prerequisites
- Python 3.11+
- Node.js 18+
- Microsoft ODBC Driver 18 for SQL Server
- Azure SQL Database (free tier) OR SQL Server Express locally
- Google Cloud account with Places API + Maps JavaScript API enabled

---

## 1. Clone & Configure

```bash
cd AliEATS
```

### Backend
```bash
cd backend
cp .env.example .env
# Edit .env with your credentials
```

### Frontend
```bash
cd ../frontend
cp .env.example .env
# Edit .env with your API URL and Google Maps key
```

---

## 2. Google API Keys

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a project → Enable these APIs:
   - **Places API**
   - **Maps JavaScript API**
   - **Geocoding API**
   - **Directions API**
3. Create 2 API keys:
   - **Backend key** (no browser restriction) → `GOOGLE_PLACES_API_KEY` + `GOOGLE_MAPS_API_KEY` in backend `.env`
   - **Frontend key** (restrict to your domain) → `VITE_GOOGLE_MAPS_API_KEY` in frontend `.env`
4. Note: Google gives $200/month free credit which covers heavy usage

---

## 3. Database Setup

### Option A: Azure SQL (Free Tier — Recommended for deployment)
1. Azure Portal → Create SQL Database → select **Free offer**
2. Copy server name, database name, username, password to backend `.env`
3. Networking: enable "Allow Azure services" + add your IP

### Option B: SQL Server Express (Local development)
1. Download SQL Server Express (free)
2. Create database: `CREATE DATABASE alieats;`
3. Update `.env`: `MSSQL_SERVER=localhost`, `MSSQL_DRIVER=ODBC Driver 18 for SQL Server`

### Install ODBC Driver (Windows)
Download from: https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server

---

## 4. Run Backend

```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt

# Tables are auto-created on first run
uvicorn app.main:app --reload --port 8000
```

API docs available at: http://localhost:8000/docs

### Seed Menu Data
After running the backend and searching for restaurants at least once:
```bash
python seed_menu.py
```

---

## 5. Run Frontend

```bash
cd frontend
npm install
npm run dev
```

App available at: http://localhost:5173

---

## 6. Deployment

### Backend → Render.com (Free)
1. Push `backend/` to GitHub
2. New Web Service on render.com → connect repo
3. **Build Command:** `bash build.sh`
4. **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add all environment variables from `.env`
6. **Note:** Free tier spins down after 15min of inactivity (cold starts ~30s)

### Frontend → Vercel (Free)
1. Push `frontend/` to GitHub
2. Import project on vercel.com
3. Framework: **Vite**
4. Add environment variables: `VITE_API_BASE_URL`, `VITE_GOOGLE_MAPS_API_KEY`
5. Deploy

### After deployment:
- Add your Vercel domain to backend `ALLOWED_ORIGINS` env var on Render
- Add your Vercel domain as HTTP referrer restriction on your frontend Google API key

---

## Architecture

```
Browser
  │
  ├─ Vercel (React + Vite)
  │    ├─ Home: restaurant search via Google Places API
  │    ├─ Restaurant detail: photos, hours, menu
  │    ├─ Cart drawer + checkout
  │    ├─ Order confirmation + live tracking map
  │    └─ Profile with avatar upload
  │
  └─ Render (FastAPI)
       ├─ /api/v1/auth — JWT login/register
       ├─ /api/v1/restaurants — Google Places cache
       ├─ /api/v1/cart — cart management
       ├─ /api/v1/orders — checkout + tracking
       ├─ /api/v1/users — profile + avatar
       └─ /api/v1/maps — directions + geocode
            │
            ├─ Azure SQL (MSSQL) — users, restaurants, carts, orders
            ├─ Google Places API — restaurant data
            └─ Azure Blob Storage — avatar images
```

---

## Feature Checklist
- [x] User registration & login (JWT)
- [x] Google Places API — real restaurants near your location
- [x] Restaurant detail page (hours, phone, website, food type, photos, rating)
- [x] Menu with food photos, prices, and ingredients
- [x] Add to cart / update quantities / remove items
- [x] Cart drawer with subtotal
- [x] Checkout with address input
- [x] Post-checkout summary (subtotal + tax + delivery fee + total)
- [x] Order confirmation page
- [x] Live tracking map (Google Maps) with simulated driver movement
- [x] Estimated delivery time
- [x] Order history
- [x] User profile with avatar upload
- [x] Lavender color theme throughout
- [x] Microsoft SQL Server database
- [x] Free deployment (Render + Vercel + Azure SQL)
