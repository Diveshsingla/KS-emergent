# 🎨 Render Free Deployment Guide

## Step 1: Convert MongoDB to PostgreSQL

### Update Backend for PostgreSQL

**1. New `requirements.txt`:**
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
asyncpg==0.29.0
databases[postgresql]==0.8.0
sqlalchemy==2.0.23
alembic==1.12.1
python-dotenv==1.0.0
pydantic==2.5.0
```

**2. Create `database.py`:**
```python
from sqlalchemy import create_database_url, MetaData, Table, Column, Integer, String, DateTime, Text
from databases import Database
import os

DATABASE_URL = os.getenv("DATABASE_URL")
database = Database(DATABASE_URL)
metadata = MetaData()

service_inquiries = Table(
    "service_inquiries",
    metadata,
    Column("id", String, primary_key=True),
    Column("name", String),
    Column("mobile", String),
    Column("email", String),
    Column("city", String),
    Column("state", String), 
    Column("pincode", String),
    Column("service_category", String),
    Column("additional_field1", String, nullable=True),
    Column("additional_field2", String, nullable=True),
    Column("additional_field3", String, nullable=True),
    Column("timestamp", DateTime)
)

contacts = Table(
    "contacts",
    metadata,
    Column("id", String, primary_key=True),
    Column("name", String),
    Column("email", String),
    Column("message", Text),
    Column("timestamp", DateTime)
)
```

**3. Update `server.py` for PostgreSQL:**
```python
from fastapi import FastAPI, HTTPException
from databases import Database
import os
import uuid
from datetime import datetime, timezone
from .database import database, service_inquiries, contacts, metadata
from sqlalchemy import create_engine

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

app = FastAPI()

@app.on_event("startup")
async def startup():
    await database.connect()
    metadata.create_all(engine)

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

@app.post("/api/service-inquiry")
async def create_service_inquiry(inquiry: ServiceInquiryCreate):
    query = service_inquiries.insert().values(
        id=str(uuid.uuid4()),
        name=inquiry.name,
        mobile=inquiry.mobile,
        email=inquiry.email,
        city=inquiry.city,
        state=inquiry.state,
        pincode=inquiry.pincode,
        service_category=inquiry.service_category,
        additional_field1=inquiry.additional_field1,
        additional_field2=inquiry.additional_field2,
        additional_field3=inquiry.additional_field3,
        timestamp=datetime.now(timezone.utc)
    )
    last_record_id = await database.execute(query)
    return {"message": "Service inquiry created successfully"}

# Similar updates for contacts table...
```

## Step 2: Setup Render Account

1. **Go to Render.com**
2. **Sign up** with GitHub (free)
3. **Connect GitHub** repository

## Step 3: Deploy Backend

1. **Create Web Service**
2. **Choose your repository**
3. **Configure:**
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn server:app --host 0.0.0.0 --port $PORT`
   - **Environment**: Python 3

## Step 4: Add Free PostgreSQL

1. **In Render dashboard** → Create PostgreSQL
2. **Choose Free tier** (limited but sufficient)
3. **Get connection string**
4. **Add to backend environment variables**

## Step 5: Deploy Frontend

1. **Create Static Site**
2. **Connect same repository**  
3. **Configure:**
   - **Build Command**: `cd frontend && yarn install && yarn build`
   - **Publish Directory**: `frontend/build`

## Step 6: Environment Variables

**Backend Service:**
```
DATABASE_URL=postgresql://user:pass@hostname:port/database
CORS_ORIGINS=https://your-frontend.onrender.com
```

**Frontend (in build process):**
```
REACT_APP_BACKEND_URL=https://your-backend.onrender.com
```

## Benefits:
✅ **Completely FREE**
✅ **PostgreSQL included**
✅ **Custom domain**
✅ **Automatic SSL**

## Limitations:
⚠️ **Services sleep after 15 min** (first load slow)
⚠️ **Need to convert from MongoDB**
⚠️ **PostgreSQL has storage limits**